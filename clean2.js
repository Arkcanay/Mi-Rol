document.addEventListener('DOMContentLoaded',()=>{
 setTimeout(()=>{
  // Menu: quitar Resumenes y Lorebook por CONTIENE, no por igual, agarra emoji y acento
  document.querySelectorAll('button,div,li,a').forEach(e=>{
    let s=e.textContent||'';
    if(s.includes('Resúmenes')||s.includes('Resumenes')||s.includes('Lorebook')){
      // solo si es boton del menu, no el contenido grande
      if(e.tagName==='BUTTON' || (e.textContent||'').trim().length<25){
        e.style.display='none';
      }
    }
  });
  // Conexion: quitar duplicadas
  document.querySelectorAll('div').forEach(d=>{
    let tx=d.textContent||'';
    if((tx.includes('Cargar modelos')||tx.includes('Verificar')) && !tx.includes('Proveedores - estilo')){
      if(d.className && (d.className.includes('card')||d.className.includes('conexion')||d.className.includes('panel'))) d.style.display='none';
    }
  });
 },800);
 // repetir cada 2 seg por si el menu se vuelve a dibujar
 setInterval(()=>{
  document.querySelectorAll('button').forEach(e=>{
    let s=e.textContent||'';
    if(s.includes('Resúmenes')||s.includes('Lorebook')) e.style.display='none';
  });
 },2000);
});
