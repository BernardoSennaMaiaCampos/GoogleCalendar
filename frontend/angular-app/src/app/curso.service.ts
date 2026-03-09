import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';

@Injectable({
  providedIn: 'root'
})
export class CursoService {

  constructor(private http: HttpClient) {}

  confirmar() {
    return this.http.post(
      'http://localhost:8000/confirmar',
      {}
    );
  }
}