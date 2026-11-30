(()=>{
 if("serviceWorker"in navigator&&(location.protocol==="https:"||location.hostname==="localhost"))window.addEventListener("load",()=>navigator.serviceWorker.register("./sw.js",{scope:"./"}).catch(()=>{}));
 const install=document.getElementById("pwa-install"),help=document.getElementById("pwa-help-button"),dialog=document.getElementById("pwa-help"),banner=document.getElementById("pwa-banner");
 if(banner&&(matchMedia("(display-mode: standalone)").matches||navigator.standalone===true))banner.hidden=true;
 let promptEvent=null;window.addEventListener("beforeinstallprompt",event=>{event.preventDefault();promptEvent=event;if(install)install.hidden=false});
 if(install)install.addEventListener("click",async()=>{if(!promptEvent)return;promptEvent.prompt();await promptEvent.userChoice;promptEvent=null;install.hidden=true});
 if(help&&dialog)help.addEventListener("click",()=>typeof dialog.showModal==="function"?dialog.showModal():dialog.setAttribute("open",""));
 if(dialog)dialog.querySelectorAll("[data-close-dialog]").forEach(button=>button.addEventListener("click",()=>dialog.close()));
})();
