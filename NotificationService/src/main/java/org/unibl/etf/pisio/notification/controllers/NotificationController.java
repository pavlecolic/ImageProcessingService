package org.unibl.etf.pisio.notification.controllers;

import org.springframework.http.ResponseEntity;
import org.springframework.messaging.simp.SimpMessagingTemplate;
import org.springframework.web.bind.annotation.*;
import org.unibl.etf.pisio.notification.models.NotificationMessage;

@RestController
@RequestMapping("/api/notify")
public class NotificationController {

    private final SimpMessagingTemplate messagingTemplate;

    public NotificationController(SimpMessagingTemplate messagingTemplate) {
        this.messagingTemplate = messagingTemplate;
    }

    @PostMapping
    public ResponseEntity<String> sendNotification(@RequestBody NotificationMessage message) {
        System.out.println("Testing, sending notification: " + message.title + " " + message.content  + " " + message.imageUrl);
        messagingTemplate.convertAndSend("/topic/session/" + message.sessionId, message);
        return ResponseEntity.ok("Notification sent: " + message);
    }

//    static class NotificationMessage {
//        public String title;
//        public String content;
//        public String imageUrl;
//    }
}
