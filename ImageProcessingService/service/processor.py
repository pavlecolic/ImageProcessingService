from PIL import Image
import torch
import numpy as np

import torchvision.utils as vutils
import cv2

from service.model import PTModel


DEPTH_MODEL_PATH = "service/models/depth_model.pth.tar"

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model = None

def _is_pil_image(image):
    return isinstance(image, Image.Image)

def _is_numpy_image(image):
    return isinstance(image, np.ndarray) and (image.ndim in {2,3})

 
def load_model():
    global model
    if model is None:
        checkpoint = torch.load(DEPTH_MODEL_PATH, map_location=device)
        state_dict = checkpoint["model_state_dict"]
        new_state_dict = {key.replace("module.", ""): value for key, value in state_dict.items()}
        model =  PTModel()
        model.load_state_dict(new_state_dict, strict=False)
        model.eval()


def apply_colormap(image):
    if len(image.shape) == 3:
        image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    image = cv2.normalize(image, None, 0, 255, cv2.NORM_MINMAX)
    image = image.astype(np.uint8)
    image = 255 - image
    return cv2.applyColorMap(image, cv2.COLORMAP_JET)


def to_tensor(pic):
    if not(_is_pil_image(pic) or _is_numpy_image(pic)):
        raise TypeError(
            'pic should be PIL Image or ndarray. Got {}'.format(type(pic)))

    if isinstance(pic, np.ndarray):
        img = torch.from_numpy(pic.transpose((2, 0, 1)))

        return img.float().div(255)

    if pic.mode == 'I':
        img = torch.from_numpy(np.array(pic, np.int32, copy=False))
    elif pic.mode == 'I;16':
        img = torch.from_numpy(np.array(pic, np.int16, copy=False))
    else:
        img = torch.ByteTensor(
            torch.ByteStorage.from_buffer(pic.tobytes()))
    if pic.mode == 'YCbCr':
        nchannel = 3
    elif pic.mode == 'I;16':
        nchannel = 1
    else:
        nchannel = len(pic.mode)
    img = img.view(pic.size[1], pic.size[0], nchannel)

    img = img.transpose(0, 1).transpose(0, 2).contiguous()
    if isinstance(img, torch.ByteTensor):
        return img.float().div(255)
    else:
        return img


def process_image(image):
    image_tensor = to_tensor(image)
    image_tensor = image_tensor.unsqueeze(0)
    output =  model(image_tensor)
    output_grid = vutils.make_grid(output.cpu(), nrow=1, normalize=False)
    output_np = output_grid.squeeze().cpu().numpy()
    if len(output_np.shape) > 2:
        output_np = np.mean(output_np, axis=0)
    output_resized = cv2.resize(output_np, (640, 480), interpolation=cv2.INTER_LINEAR)
    output_colored = apply_colormap(output_resized)
    return output_colored


