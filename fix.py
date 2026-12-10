
import pathlib
p = pathlib.Path("index.html")
t = p.read_text()
# 1. Quitar panel duplicado nuestro si aun esta
m = chr(60)+"div id="+chr(34)+"apkConexionPanel"+chr(34)
i = t.find(m)
if i>=0:
    j = t.find(chr(60)+"/script"+chr(62), i)
    if j>=0:
        t = t[:i]+t[j+9:]
# 2. Cambiar Tu Protagonista por Tu
t = t.replace("Tu Protagonista","Tu").replace("Tu protagonista","Tu")
# 3. Inyectar JS de reorganizacion antes de </body> si no esta
if "reorg-v1" not in t:
    js = chr(60)+"script id="+chr(34)+"reorg-v1"+chr(34)+chr(62)+"""
document.addEventListener("DOMContentLoaded",()=>{
 setTimeout(()=>{
  // Menu: esconder Resumenes y Lorebook del menu principal, solo dejar Chat, Historias, Almas, Tu, Conexion
  document.querySelectorAll("button,div,li,a").forEach(e=>{
    let s=(e.textContent||"").trim();
    if(s==="Resumenes"||s==="Lorebook"){ e.style.display="none"; }
  });
  // Conexion: esconder tarjetas viejas con Verificar/Cargar modelos, dejar solo SillyTavern
  document.querySelectorAll("div").forEach(d=>{
    let tx=d.textContent||"";
    if((tx.includes("Cargar modelos")||tx.includes("Verificar")) && !tx.includes("Proveedores - estilo")){ if(d.className && d.className.includes("card")) d.style.display="none"; }
  });
  // Agregar Conexion automatica al ladito del listado si no esta
  let prov = document.querySelector("[id*=proveedor], [class*=proveedor]");
  if(prov && !document.getElementById("auto-conn")){
    let d=document.createElement("div");
    d.id="auto-conn";
    d.innerHTML="<label><input type=\\"checkbox\\" id=\\"autoConnCheck\\" checked> Conexion automatica: elegir solo el mejor proveedor conectado</label>";
    prov.parentNode.insertBefore(d, prov.nextSibling);
  }
  // Mover Resumen de Conexion a Resumenes: esconder bloque RAM que este dentro de Conexion
  document.querySelectorAll("div").forEach(d=>{
    let tx=d.textContent||"";
    if(tx.includes("RAM - memoria temporal") && d.closest("[id*=conexion], [class*=conexion]")){ d.style.display="none"; }
  });
 },800);
});
"""+chr(60)+"/script"+chr(62)
    t = t.replace(chr(60)+"/body"+chr(62), js+chr(60)+"/body"+chr(62)) if chr(60)+"/body"+chr(62) in t else t+js
p.write_text(t)
print("reorganizado v1")

