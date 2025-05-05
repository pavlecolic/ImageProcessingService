import { Injectable } from '@angular/core';
import { HttpClient, HttpEvent, HttpRequest } from '@angular/common/http';
import {Observable} from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class ImageUploadService {

  private baseUrl = 'http://localhost:8080';

  constructor(private http: HttpClient) { }

  uploadImage(file: File, sessionId: string) : Observable<HttpEvent<any>> {
    const formData: FormData = new FormData();
    formData.append('image', file);
    formData.append('sessionId', sessionId)
    const req = new HttpRequest('POST', `${this.baseUrl}/upload`, formData, {
      reportProgress: true,
      responseType: 'json'
    });

    return this.http.request(req);
  }

  getDepthMap(imageId: string): Observable<any> {
    return this.http.get(`${this.baseUrl}/depthmap/${imageId}`);
  }

  getProcessedImages(): Observable<any[]> {
    return this.http.get<any[]>(`${this.baseUrl}/images`);
  }
}
