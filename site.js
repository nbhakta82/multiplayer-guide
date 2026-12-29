// The menu scrolls sideways on a narrow screen: show the page the reader is on. Copy buttons for the prompts.
(() => {
  const nav = document.querySelector('nav'), here = nav && nav.querySelector('[aria-current]');
  if (here && nav.scrollWidth > nav.clientWidth) nav.scrollLeft += here.getBoundingClientRect().left - nav.getBoundingClientRect().left - 12;
  const addr = document.getElementById('addr');
  if (addr) addr.addEventListener('input', () => {
    document.querySelectorAll('.addr-here').forEach((s) => { s.textContent = addr.value.trim() || 'PROJECT-ADDRESS'; });
  });
  document.querySelectorAll('.say').forEach((box) => {
    const text = box.querySelector('q') || box;
    const button = document.createElement('button');
    button.type = 'button';
    button.textContent = 'Copy';
    button.onclick = async () => {
      const blank = addr && box.querySelector('.addr-here') && !/^https:\/\/github\.com\/[\w.-]+\/[\w.-]+\/?$/.test(addr.value.trim());
      if (blank) { button.textContent = 'Type the project address first'; addr.focus(); return; }
      try { await navigator.clipboard.writeText(text.textContent.trim()); button.textContent = 'Copied'; }
      catch { button.textContent = 'Select and copy by hand'; }
    };
    box.prepend(button);
  });
})();
