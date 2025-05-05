package org.unibl.etf.pisio.upload.controllers;

import com.fasterxml.jackson.databind.ObjectMapper;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.kafka.core.KafkaTemplate;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.multipart.MultipartFile;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.HashMap;
import java.util.Map;
import java.util.UUID;

@RestController
@RequestMapping("/upload")
public class UploadController {

    private final KafkaTemplate<String, String> kafkaTemplate;

    private final String TOPIC = "image_topic";

    public UploadController(KafkaTemplate<String, String> kafkaTemplate) {
        this.kafkaTemplate = kafkaTemplate;
    }

    @PostMapping
    public ResponseEntity<?> uploadImage(@RequestParam("image") MultipartFile file, @RequestParam("sessionId") String sessionId) throws IOException {
        if (file.isEmpty()) {
            return ResponseEntity.badRequest().body("File is empty");
        }

        String fileId = UUID.randomUUID().toString();
        String filename = fileId + "_" + file.getOriginalFilename();
        Path path = Paths.get("uploads/" + filename);
        Files.createDirectories(path.getParent());
        Files.write(path, file.getBytes());

        Map<String, String> data = new HashMap<>();
        data.put("id", fileId);
        data.put("filename", filename);
            // TODO: add shared volume, bind mount... change to relative path.toString()
        data.put("path", path.toString());
        data.put("sessionId", sessionId);
        kafkaTemplate.send(TOPIC, new ObjectMapper().writeValueAsString(data));

        return ResponseEntity.ok(Map.of(
                "message", "Image uploaded and queued",
                "id", fileId,
                "status", "queued"
        ));
    }
}
