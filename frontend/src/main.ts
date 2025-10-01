import { bootstrapApplication } from '@angular/platform-browser';
import { Component, signal } from '@angular/core';

@Component({
  selector: 'app-root',
  standalone: true,
  template: `
    <h2>Real-Time Multimodal Intelligence</h2>
    <button (click)="load()">Load Metrics</button>
    <pre>{{ data() | json }}</pre>
  `
})
class AppComponent {
  data = signal<any>({});
  async load(){
    try{
      const res = await fetch('http://localhost:8000/api/v1/metrics/summary');
      this.data.set(await res.json());
    }catch(e){ this.data.set({error:String(e)}); }
  }
}
bootstrapApplication(AppComponent);
