package org.unibl.etf.pisio.notification.controllers;

import org.springframework.messaging.simp.SimpMessagingTemplate;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/notify")
public class NotificationController {

    private final SimpMessagingTemplate messagingTemplate;

    public NotificationController(SimpMessagingTemplate messagingTemplate) {
        this.messagingTemplate = messagingTemplate;
    }

    @PostMapping
    public void sendNotification(@RequestBody NotificationMessage message) {
        messagingTemplate.convertAndSend("/topic/notifications", message);
    }

    static class NotificationMessage {
        public String title;
        public String content;
        public String imageUrl;
    }
}
