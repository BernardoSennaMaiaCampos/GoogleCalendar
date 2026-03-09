import { Component } from '@angular/core';
import { CursoService } from './curso.service';

@Component({
  selector: 'app-root',
  template: `
    <h1>Inscrição no Curso</h1>

    <button (click)="confirmar()">
      Confirmar inscrição
    </button>

    <p *ngIf="link">
      Evento criado:
      <a [href]="link" target="_blank">
        Abrir no Google Calendar
      </a>
    </p>
  `
})
export class AppComponent {

  link: string = '';

  constructor(private cursoService: CursoService) {}

  confirmar() {

    this.cursoService.confirmar()
      .subscribe((res: any) => {

        this.link = res.evento_calendar;

      });

  }
}