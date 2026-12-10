document.addEventListener('DOMContentLoaded',()=>{
 setTimeout(()=>{
  document.querySelectorAll('button,div,li,a').forEach(e=>{
    let s=(e.textContent||'').trim();
    if(s==='Resumenes'||s==='Lorebook'){ e.style.display='none'; }
  });
  document.querySelectorAll('div').forEach(d=>{
    let tx=d.textContent||'';
    if((tx.includes('Cargar modelos')||tx.includes('Verificar')) && !tx.includes('Proveedores - estilo')){
      if(d.className && d.className.includes('card')) d.style.display='none';
    }
  });
 },900);
});
