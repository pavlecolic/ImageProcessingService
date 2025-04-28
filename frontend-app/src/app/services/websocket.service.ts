import { Injectable } from '@angular/core';
import { Client } from '@stomp/stompjs';
import SockJS from 'sockjs-client';

@Injectable({
  providedIn: 'root'
})
export class WebsocketService {

  private stompClient: Client;

  constructor() {
    this.stompClient = new Client({
      brokerURL: 'ws://notification-service:9000/ws', // backend WebSocket endpoint
      connectHeaders: {},
      debug: function (str) {
        console.log(str);
      },
      reconnectDelay: 5000,
      heartbeatIncoming: 4000,
      heartbeatOutgoing: 4000,
      webSocketFactory: () => new SockJS('http://notification-service:9000/ws'),
    });
  }

  connect() {
    this.stompClient.activate();
  }

  subscribeToImageNotifications(onMessage: (msg: any) => void) {
    this.stompClient.onConnect = () => {
      console.log("CONNECTED!")
      this.stompClient.subscribe('/topic/notifications', message => {
        console.log("Received!")
        const body = JSON.parse(message.body);
        onMessage(body);
      });
    };
  }

  disconnect() {
    this.stompClient.deactivate();
  }
}

