import {Injectable, OnDestroy} from '@angular/core';
import { Client, Message } from '@stomp/stompjs';
import SockJS from 'sockjs-client';
import {BehaviorSubject} from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class WebsocketService implements OnDestroy {

  private stompClient!: Client
  private isConnected = new BehaviorSubject<boolean>(false);
  public connectionStatus$ = this.isConnected.asObservable();



  constructor() {
    this.initializeWebSocketConnection();
  }

  private initializeWebSocketConnection() {
    this.stompClient = new Client({
      webSocketFactory: () => new SockJS("http://localhost:9000/ws"),
      connectHeaders: {},
      debug: (str) => console.log('[STOMP]', str),
      reconnectDelay: 5000,
      heartbeatIncoming: 4000,
      heartbeatOutgoing: 4000,

      onConnect: () => {
        console.log('[WebSocket] Connected');
        this.isConnected.next(true);
      },
      onDisconnect: () => {
        console.log('[WebSocket] Disconnected')
        this.isConnected.next(false);
      },
      onStompError: (frame) => {
        console.error('[STOMP] Error:', frame.headers.valueOf());
      }
    });
    this.stompClient.activate();
  }


  connect() {
    this.stompClient.activate();
  }

  subscribe(topic: string, callback: (message: any) => void) {
    // if(!this.stompClient.connected) {
    //   console.error('[WebSocket] Not connected');
    //   return;
    // }
    //
    // const subscription = this.stompClient.subscribe(topic, (message) => {
    //   try {
    //     const parsedMessage = JSON.parse(message.body);
    //     console.log(parsedMessage);
    //     callback(parsedMessage);
    //   } catch(error) {
    //     console.error('[WebSocket] Failed to parse message: ', error);
    //   }
    // });
    this.stompClient.onConnect = () => {
      this.stompClient.subscribe(topic, (message: Message) => {
        callback(JSON.parse(message.body));
      });
    };
  }

  ngOnDestroy() {
    this.disconnect();
  }

  // subscribeToImageNotifications(onMessage: (msg: any) => void) {
  //   this.stompClient.onConnect = () => {
  //     console.log("CONNECTED!")
  //     this.stompClient.subscribe('/topic/notifications', message => {
  //       console.log("Received!")
  //       const body = JSON.parse(message.body);
  //       onMessage(body);
  //     });
  //   };
  // }

  disconnect() {
    if (this.stompClient?.active) {
      this.stompClient.deactivate();
      console.log('[WebSocket] Disconnected manually.');
    }
  }


}

