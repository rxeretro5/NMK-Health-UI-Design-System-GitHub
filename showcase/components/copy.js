(() => {
  const button=document.getElementById('copy-python');
  button.onclick=()=>NMK.copy(document.getElementById('component-code').textContent);
})();
