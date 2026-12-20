(() => {
  const root = document.documentElement;
  const locale = root.lang === 'fr' ? 'fr' : root.lang === 'en' ? 'en' : 'es';
  const messages = {
    es: {load: 'No se ha podido cargar la muestra. Inténtalo más tarde.', play: 'Reproduciendo: ', error: 'No se ha podido reproducir la muestra.'},
    en: {load: 'The sample could not be loaded. Please try again later.', play: 'Playing: ', error: 'The sample could not be played.'},
    fr: {load: 'Impossible de charger l’extrait. Veuillez réessayer plus tard.', play: 'Lecture : ', error: 'Impossible de lire l’extrait.'}
  }[locale];
  const system = window.matchMedia('(prefers-color-scheme: dark)');
  const storageKey = 'tablao-apariencia';
  let preference = 'auto';
  try { const saved = localStorage.getItem(storageKey); if (['auto', 'light', 'dark'].includes(saved)) preference = saved; } catch {}
  function applyTheme() {
    root.dataset.theme = preference === 'auto' ? (system.matches ? 'dark' : 'light') : preference;
    document.querySelectorAll('[data-theme-choice]').forEach(button => button.setAttribute('aria-pressed', String(button.dataset.themeChoice === preference)));
  }
  applyTheme();
  system.addEventListener('change', () => { if (preference === 'auto') applyTheme(); });
  document.addEventListener('DOMContentLoaded', () => {
    applyTheme();
    document.querySelectorAll('[data-theme-choice]').forEach(button => button.addEventListener('click', () => {
      preference = button.dataset.themeChoice;
      try { localStorage.setItem(storageKey, preference); } catch {}
      applyTheme();
    }));
    // Añadir las rutas de los dos archivos cuando estén disponibles.
    const samples = { conSordina: '', sinSordina: '' };
    let playing = null;
    Object.entries(samples).forEach(([key, source]) => {
      const button = document.querySelector('[data-sample="' + key + '"]');
      if (!button || !source) return;
      const audio = new Audio(source);
      audio.preload = 'none';
      button.disabled = false;
      const status = document.getElementById('sample-status');
      const reset = () => { button.setAttribute('aria-pressed', 'false'); if (playing && playing.audio === audio) playing = null; };
      audio.addEventListener('ended', reset);
      audio.addEventListener('error', () => { reset(); status.textContent = messages.load; });
      button.addEventListener('click', async () => {
        if (playing && playing.audio === audio) { audio.pause(); reset(); return; }
        if (playing) { playing.audio.pause(); playing.audio.currentTime = 0; playing.button.setAttribute('aria-pressed', 'false'); }
        playing = { audio, button };
        button.setAttribute('aria-pressed', 'true');
        status.textContent = messages.play + button.dataset.sampleLabel;
        try { await audio.play(); } catch { reset(); status.textContent = messages.error; }
      });
    });
  });
})();
