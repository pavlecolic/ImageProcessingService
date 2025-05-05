import {Component, OnDestroy, OnInit, Renderer2} from '@angular/core';
import {MatCardModule} from '@angular/material/card';
import {CommonModule} from '@angular/common';
import {MatButtonModule} from '@angular/material/button';
import {ImageUploadService} from '../../services/image-upload.service';
import {NgxSpinnerModule, NgxSpinnerService} from 'ngx-spinner';
import {ToastrModule, ToastrService} from 'ngx-toastr';
import {MatProgressBarModule} from '@angular/material/progress-bar';
import {FlexLayoutModule} from '@angular/flex-layout';
import { MatIconModule } from '@angular/material/icon';
import { BrowserAnimationsModule } from '@angular/platform-browser/animations';
import {WebsocketService} from '../../services/websocket.service';

@Component({
  selector: 'app-image-upload',
  standalone: true,
  imports: [
    MatCardModule,
    CommonModule,
    MatButtonModule,
    MatProgressBarModule,
    FlexLayoutModule,
    NgxSpinnerModule,
    MatIconModule,

  ],
  templateUrl: './image-upload.component.html',
  styleUrl: './image-upload.component.css'
})
export class ImageUploadComponent implements OnInit, OnDestroy {
  selectedFile: File | null = null;
  uploadProgress: number | null = null;
  previewUrl: string | ArrayBuffer | null = null;
  depthMapUrl: string | null = null;
  processingComplete = false;
  imageId: string | null = null;

  sessionId: string | null = null;

  notification: any;

  constructor(
    private uploadService: ImageUploadService,
    private spinner: NgxSpinnerService,
    private toastr: ToastrService,
    private websocketService: WebsocketService,
    private renderer: Renderer2
  ) { }

  ngOnInit(): void {
    // this.websocketService.connect();
    // this.websocketService.subscribeToImageNotifications((msg) => {
    //   console.log('Image processed:', msg);
    //   this.processedImageUrl = msg.imageUrl; // update frontend
    // });
    this.sessionId = crypto.randomUUID();
    this.websocketService.subscribe(`/topic/session/${this.sessionId}`, (message) => {
      this.notification = message;
      console.log('New notification:', message);

      if (message && message.imageUrl) {
        this.depthMapUrl = message.imageUrl;
        this.processingComplete = true;
        this.spinner.hide()
      }
    });
    this.websocketService.connectionStatus$.subscribe((isConnected) => {
      console.log('WebSocket connected:', isConnected);
    });
  }

  ngOnDestroy() {
    this.websocketService.disconnect();
  }

  onFileSelected(event: any): void {
    this.selectedFile = event.target.files[0] as File;
    this.previewImage();
    this.resetState();
  }

  previewImage(): void {
    if (!this.selectedFile) return;

    const reader = new FileReader();
    reader.readAsDataURL(this.selectedFile);
    reader.onload = () => {
      this.previewUrl = reader.result;
    };
  }

  uploadImage(): void {
    if (!this.selectedFile) {
      this.toastr.warning('Please select an image first');
      return;
    }

    this.spinner.show();
    this.uploadService.uploadImage(this.selectedFile, this.sessionId).subscribe(
      (event: any) => {
        if (event.type === 1 && event.loaded && event.total) {
          this.uploadProgress = Math.round(100 * event.loaded / event.total);
        } else if (event.body) {
          this.imageId = event.body.imageId;
          //this.pollForDepthMap();

        }
      },
      (error) => {
        this.spinner.hide();
        this.toastr.error('Upload failed');
        console.error(error);
      }
    );
  }


  resetState(): void {
    this.uploadProgress = null;
    this.depthMapUrl = null;
    this.processingComplete = false;
    this.imageId = null;
  }

  downloadDepthMap(): void {
    if (!this.depthMapUrl) return;

    const link = this.renderer.createElement('a');
    this.renderer.setAttribute(link, 'href', this.depthMapUrl);
    this.renderer.setAttribute(link, 'download', `depth-map-${this.imageId}.png`);
    this.renderer.appendChild(document.body, link);
    link.click();
    this.renderer.removeChild(document.body, link);
  }

}
