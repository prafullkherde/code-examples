import { isPlatformBrowser } from '@angular/common';
import { Component, inject, PLATFORM_ID, signal } from '@angular/core';

@Component({
  imports: [],
  selector: 'app-root',
  styleUrl: './app.css',
  templateUrl: './app.html',
})
export class App {
  protected readonly title = 'Angular SSR capstone';
  protected readonly renderedInBrowser = signal(false);
  private readonly platformId = inject(PLATFORM_ID);

  constructor() {
    // Browser-only APIs must be guarded because this constructor also runs on the server.
    this.renderedInBrowser.set(isPlatformBrowser(this.platformId));
  }
}
