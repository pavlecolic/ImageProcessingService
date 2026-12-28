# Image Processing Service

A microservice application that turns an RGB image into a depth map. The user uploads an image in the browser, a neural network estimates its depth, and the result is shown on the page, ready to download.

Built as a project for the *Projektovanje informacionih sistema u internet okruženju* (PISIO) course.

## How it works

1. The frontend sends the image to the upload service.
2. The upload service saves it to a shared volume and publishes a message to the Kafka topic `image_topic`.
3. The image processor consumes the message, runs the depth model, and saves the depth map.
4. The image processor calls the notification service, which notifies the browser over WebSocket.
5. The browser loads the depth map from the storage service.

## Services

| Service | Folder | Technology | Port |
| --- | --- | --- | --- |
| Frontend | `frontend-app` | Angular 19, served by nginx | 4201 |
| Upload service | `UploadService` | Java 21, Spring Boot | 8080 |
| Image processor | `ImageProcessingService` | Python, Flask, PyTorch | 5000 |
| Notification service | `NotificationService` | Java 21, Spring Boot, STOMP over WebSocket | 9000 |
| Storage service | `StorageService` | Java 21, Spring Boot | 9010 |
| Kafka | - | Kafka with ZooKeeper | 9092 |
| Kafka UI | - | `provectuslabs/kafka-ui` | 8081 |

The depth model is an encoder-decoder network with a DenseNet-169 encoder.

## Running with Docker Compose

You need Docker with Docker Compose, and JDK 21.

1. Place the trained model weights at `ImageProcessingService/service/models/depth_model.pth.tar`.

2. Build the JAR in each of `UploadService`, `NotificationService` and `StorageService`, because the Dockerfiles copy it from `target/`:

   ```bash
   ./mvnw clean package -DskipTests
   ```

   On Windows, use `mvnw.cmd` instead of `./mvnw`.

3. Start everything from the `docker` folder:

   ```bash
   cd docker
   docker compose up --build
   ```

4. Open <http://localhost:4201> and click **Home** to reach the upload page.

> **Image versions:** `openjdk:21-jdk-slim`, used by the Java Dockerfiles, is no longer on Docker Hub; `eclipse-temurin:21-jdk` is a replacement. The Compose file uses ZooKeeper, which Confluent Platform 8 no longer supports, so pin both Confluent images to a 7.x tag, such as `7.9.0`, instead of `latest`.

## API

| Method | URL | Description |
| --- | --- | --- |
| `POST` | `http://localhost:8080/upload` | Upload an image as form data with the fields `image` and `sessionId` |
| `GET` | `http://localhost:9010/api/storage/{imageName}` | Get a generated depth map |
| `POST` | `http://localhost:9000/api/notify` | Send a notification to a session (used by the image processor) |

The browser connects to `http://localhost:9000/ws` and subscribes to `/topic/session/{sessionId}`.

## Other folders

- `docker/`: Docker Compose setup
- `k8s/`, `Persistence/`: Kubernetes manifests (work in progress)
- `nginx/`: reverse proxy configuration (not used by Docker Compose)
- `kafka/`: Compose file that runs only Kafka and ZooKeeper
- `anaconda-env.yml`: Conda environment for working on the image processor
