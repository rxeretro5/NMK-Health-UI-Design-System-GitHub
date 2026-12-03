(() => {
  const root = document.documentElement;
  let stored;
  try { stored = localStorage.getItem('nmk-theme'); } catch (_) {}
  let theme = ['light', 'dark'].includes(stored) ? stored : 'light';
  const apply = () => {
    root.dataset.theme = theme;
    document.querySelectorAll('[data-theme-toggle]').forEach(button => {
      button.setAttribute('aria-pressed', String(theme === 'dark'));
      button.lastElementChild.textContent = theme === 'dark' ? 'โหมดสว่าง' : 'โหมดมืด';
    });
    document.dispatchEvent(new CustomEvent('nmktheme', { detail: theme }));
  };
  root.dataset.theme = theme;
  addEventListener('DOMContentLoaded', () => {
    apply();
    document.querySelectorAll('[data-theme-toggle]').forEach(button => button.addEventListener('click', () => {
      theme = theme === 'light' ? 'dark' : 'light';
      try { localStorage.setItem('nmk-theme', theme); } catch (_) {}
      apply();
    }));
  });
  window.NMK = {
    toast(message) {
      const toast = document.querySelector('#toast');
      if (!toast) return;
      toast.textContent = message;
      toast.hidden = false;
      clearTimeout(this.timer);
      this.timer = setTimeout(() => { toast.hidden = true; }, 4400);
    },
    async copy(value) {
      try {
        if (!navigator.clipboard) throw new Error('Use local fallback');
        await navigator.clipboard.writeText(value);
        this.toast('คัดลอกแล้ว');
      } catch (_) {
        const box = document.createElement('textarea');
        box.value = value;
        box.style.position = 'fixed';
        box.style.left = '-999px';
        document.body.append(box);
        box.select();
        const previous = document.activeElement;
        let copied = false;
        try { copied = document.execCommand('copy'); } catch (_) {}
        box.remove();
        if (previous && previous !== box) previous.focus();
        if (copied) this.toast('คัดลอกแล้ว');
        else {
          const dialog = document.createElement('dialog');
          const label = document.createElement('label');
          label.className = 'field';
          label.textContent = 'เลือกข้อความแล้วกด Ctrl+C';
          const manual = document.createElement('textarea');
          manual.value = value;
          manual.readOnly = true;
          label.append(manual);
          const close = document.createElement('button');
          close.className = 'btn';
          close.textContent = 'ปิด';
          close.onclick = () => dialog.close();
          dialog.append(label, close);
          dialog.onclose = () => dialog.remove();
          document.body.append(dialog);
          dialog.showModal();
          manual.select();
        }
      }
    }
  };
})();
