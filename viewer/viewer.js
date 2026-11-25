"use strict";
const byId = id => document.getElementById(id);
const sceneChoice = byId("scene");
const cameraChoice = byId("camera");
const measure = byId("measure");
const statusLine = byId("status");

async function start() {
  if (!window.X3D) throw new Error("X_ITE fehlt. Bitte npm ci im Projektordner ausführen.");
  await X3D();
  const browser = byId("canvas").browser;
  const response = await fetch("../docs/diagnose/registrierung.json");
  if (!response.ok) throw new Error("Registrierung fehlt. Bitte scripts/registration.py ausführen.");
  const registration = await response.json();
  const [[a,b],[c,d]] = registration.matrix;
  const det = a*d-b*c;
  const north = new X3D.SFVec3f(c,0,d).normalize();
  const viewDown = new X3D.SFRotation(1,0,0,-Math.PI/2);
  const yaw = new X3D.SFRotation(0,1,0,Math.atan2(-north.x,-north.z));
  // X_ITE composes rotations in application order: tilt the camera, then turn about world Y.
  const northView = viewDown.multiply(yaw);
  let observer, probe, viewpoints, lastPosition;
  const overlay = byId("overlay");
  let overlaySwitch;
  function coordinates(point) {
    const x = point.x-registration.offset[0], z = point.z-registration.offset[1];
    const east = registration.originEN[0] + (x*d-z*c)/det;
    const northing = registration.originEN[1] + (z*a-x*b)/det;
    byId("xyz").textContent = ["X","Y","Z"].map((k,i)=> k+" "+point[i].toFixed(1)).join("   ");
    byId("utm").textContent = "E "+east.toFixed(1)+" m   N "+northing.toFixed(1)+" m";
  }
  function compass(rotation) {
    const v = rotation.inverse().multVec(north);
    const arrow = byId("arrow");
    arrow.textContent = Math.hypot(v.x,v.y)<.015 ? (v.z>0?"⊙":"⊗") : "↑";
    arrow.style.transform = "rotate("+Math.atan2(v.x,v.y)+"rad)";
  }
  function resetMeasure() {
    probe.enabled = measure.checked;
    byId("label").textContent = measure.checked ? "Oberflächenpunkt · VRML" : "Kameraposition · VRML";
    if (!measure.checked && lastPosition) coordinates(lastPosition);
    else byId("xyz").textContent = byId("utm").textContent = "–";
  }
  async function loadScene() {
    const previousCamera = cameraChoice.selectedOptions[0]?.text;
    sceneChoice.disabled = cameraChoice.disabled = measure.disabled = overlay.disabled = true;
    measure.checked = false;
    lastPosition = null;
    byId("xyz").textContent = byId("utm").textContent = "–";
    statusLine.textContent = "VRML wird geladen …";
    try {
      const scene = await browser.createX3DFromURL(new X3D.MFString(sceneChoice.value));
      viewpoints = Array.from(scene.rootNodes).filter(node => node.getNodeTypeName()==="Viewpoint");
      const plan = scene.createNode("Viewpoint");
      plan.description = "Hafen · Gitternord oben";
      // Centre the common north view on the port window in local UTM metres.
      const portX = registration.offset[0]+80.5*a+73*c;
      const portZ = registration.offset[1]+80.5*b+73*d;
      plan.position = new X3D.SFVec3f(portX,423,portZ);
      plan.centerOfRotation = new X3D.SFVec3f(portX,0,portZ);
      plan.orientation = northView;
      viewpoints.push(plan);
      scene.rootNodes.push(plan);
      const lines = scene.createNode("Inline");
      lines.url = new X3D.MFString(new URL("../docs/diagnose/osm-prueflinien.wrl",location.href).href);
      overlaySwitch = scene.createNode("Switch");
      overlaySwitch.children = new X3D.MFNode(lines);
      overlaySwitch.whichChoice = overlay.checked ? 0 : -1;
      scene.rootNodes.push(overlaySwitch);
      observer = scene.createNode("ProximitySensor");
      observer.size = new X3D.SFVec3f(100000,100000,100000);
      observer.addFieldCallback("heading","orientation_changed",compass);
      observer.addFieldCallback("location","position_changed",p=>{
        lastPosition = p;
        if (!measure.checked) coordinates(p);
      });
      probe = scene.createNode("TouchSensor");
      probe.addFieldCallback("pick","hitPoint_changed",p=>{ if (measure.checked) coordinates(p); });
      probe.addFieldCallback("exit","isOver",over=>{
        if (!over && measure.checked) byId("xyz").textContent = byId("utm").textContent = "–";
      });
      scene.rootNodes.push(observer,probe);
      resetMeasure();
      await browser.replaceWorld(scene);
      cameraChoice.replaceChildren(...viewpoints.map((v,i)=>new Option(v.description,String(i))));
      viewpoints.forEach((v,i)=>v.addFieldCallback("selected","isBound",bound=>{
        if (bound) cameraChoice.value = String(i);
      }));
      const initial = viewpoints.find(v => v.description === previousCamera) || viewpoints[0];
      initial.set_bind = true;
      cameraChoice.value = String(viewpoints.indexOf(initial));
      compass(initial.orientation);
      cameraChoice.disabled = measure.disabled = overlay.disabled = false;
      statusLine.textContent = "Ziehen zum Drehen · Mausrad zum Zoomen";
    } finally { sceneChoice.disabled = false; }
  }
  function failed(error) { statusLine.textContent = "Ladefehler · "+error.message; console.error(error); }
  sceneChoice.onchange = ()=>loadScene().catch(failed);
  cameraChoice.onchange = ()=>{viewpoints[Number(cameraChoice.value)].set_bind = true;};
  measure.onchange = resetMeasure;
  overlay.onchange = ()=>{overlaySwitch.whichChoice = overlay.checked ? 0 : -1;};
  await loadScene();
}
start().catch(error=>{statusLine.textContent = error.message; console.error(error);});
