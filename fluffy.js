const kr = n => new Intl.NumberFormat("nb-NO",{style:"currency",currency:"NOK",maximumFractionDigits:0}).format(n);
const FL_FARGER = [
  {navn:"Rosa", hex:"#E9B9C4"}, {navn:"Smørgul", hex:"#F2CF6B"}, {navn:"Salvie", hex:"#B7CCA8"},
  {navn:"Lyseblå", hex:"#A9C8E4"}, {navn:"Lavendel", hex:"#C7B5E2"}, {navn:"Fersken", hex:"#F4B48E"},
  {navn:"Hvit", hex:"#F4F1EC"}, {navn:"Terrakotta", hex:"#C95E30"}
];
/* Pris per bokstav: [vanlig, fra 6 bokstaver] */
const FL_PRIS = {hylle10:[50,45], hylle12:[55,50], vegg:[50,45]};
const flPris = (antall,type) => antall * FL_PRIS[type][antall >= 6 ? 1 : 0];
const FL_TYPER = {hylle10:"Til hylla, 10 cm", hylle12:"Til hylla, 12 cm", vegg:"Til veggen, 12 cm, flate"};
function lys(hex,amt){const n=parseInt(hex.slice(1),16);let r=n>>16,g=n>>8&255,b=n&255;const f=c=>Math.max(0,Math.min(255,Math.round(amt>0?c+(255-c)*amt:c*(1+amt))));return `rgb(${f(r)},${f(g)},${f(b)})`;}
let puffId=0;
function puff(tekst, farge, flat, kort, slice){
  const t=(tekst||"").toUpperCase().replace(/[^A-ZÆØÅ ]/g,"").slice(0,14)||"A";
  const n=t.length, id="pf"+(++puffId);
  const W=kort?400:Math.max(420,n*112+90), H=kort?500:(flat?230:260);
  const fs=kort?Math.min(150,330/Math.max(n,2)*1.25):150;
  const y=kort?(flat?300:330):(flat?165:180);
  const hylle=kort?H-150:H-44;
  const esc=t.replace(/&/g,"&amp;").replace(/</g,"&lt;");
  return `<svg viewBox="0 0 ${W} ${H}" ${slice?'preserveAspectRatio="xMidYMid slice"':''} xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Forhåndsvisning: ${esc}">
    <defs>
      <linearGradient id="${id}g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${lys(farge,.28)}"/><stop offset="1" stop-color="${lys(farge,-.12)}"/></linearGradient>
      <filter id="${id}b" x="-15%" y="-15%" width="130%" height="150%">
        <feGaussianBlur in="SourceAlpha" stdDeviation="9" result="blur"/>
        <feSpecularLighting in="blur" surfaceScale="7" specularConstant=".75" specularExponent="16" lighting-color="#ffffff" result="spec"><fePointLight x="${W*.3}" y="-260" z="260"/></feSpecularLighting>
        <feComposite in="spec" in2="SourceAlpha" operator="in" result="glans"/>
        <feComposite in="SourceGraphic" in2="glans" operator="arithmetic" k1="0" k2="1" k3=".9" k4="0" result="lit"/>
        <feDropShadow in="lit" dx="0" dy="${flat?5:11}" stdDeviation="${flat?5:8}" flood-color="#6B4A3A" flood-opacity=".3"/>
      </filter>
    </defs>
    <rect width="${W}" height="${H}" fill="${flat?"#F7EEE7":"#FFF8F2"}"/>
    ${flat?"":`<rect y="${hylle}" width="${W}" height="${H-hylle}" fill="#EED8C6"/><rect y="${hylle}" width="${W}" height="5" fill="#E3C6B0"/>`}
    <text x="${W/2}" y="${y}" font-family="Fredoka,system-ui,sans-serif" font-weight="700" font-size="${fs}" text-anchor="middle" letter-spacing="${Math.round(fs*.09)}"
      fill="url(#${id}g)" stroke="url(#${id}g)" stroke-width="${Math.round(fs*.16)}" stroke-linejoin="round" paint-order="stroke" filter="url(#${id}b)">${esc}</text>
  </svg>`;
}

{
  const fEl=document.getElementById("fl-farger");
  fEl.innerHTML=FL_FARGER.map((f,i)=>`<label title="${f.navn}"><input type="radio" name="fl-farge" value="${i}" ${i===0?"checked":""} aria-label="${f.navn}"><span style="background:${f.hex}"></span></label>`).join("");
  const tekstEl=document.getElementById("fl-tekst"), feil=document.getElementById("fl-feil");
  const valgt=()=>({type:document.querySelector('input[name=fl-type]:checked').value, farge:FL_FARGER[+document.querySelector('input[name=fl-farge]:checked').value]});
  function oppdater(){
    const raw=tekstEl.value.toUpperCase(), ren=raw.replace(/[^A-ZÆØÅ ]/g,"");
    feil.hidden = raw===ren; if(raw!==ren) feil.textContent="Bare bokstaver kan brukes. Tall og tegn skriver du i forespørselen.";
    const v=valgt(), antall=ren.replace(/ /g,"").length;
    document.getElementById("fl-svg").innerHTML=puff(ren||"A", v.farge.hex, v.type==="vegg");
    document.getElementById("fl-info").textContent=`${antall} ${antall===1?"bokstav":"bokstaver"} · ${FL_TYPER[v.type]} · ${v.farge.navn}`;
    document.getElementById("fl-fargenavn").textContent=v.farge.navn;
    document.getElementById("fl-pris").textContent = antall ? kr(flPris(antall,v.type)) : "";
    const timer=antall*4, dogn=Math.ceil(timer/24); document.getElementById("fl-tid").textContent = antall ? `Hver bokstav printes for seg og tar ca. 4 timer, så dette navnet tar ca. ${timer} timer å lage${timer>24?` (ca. ${dogn} døgn)`:""} før det sendes.` : "";
    const pp=FL_PRIS[v.type]; document.getElementById("fl-prisinfo").textContent=`${pp[0]} kr per bokstav, ${pp[1]} kr per bokstav fra 6 bokstaver. Frakt kommer i tillegg.`;
  }
  document.getElementById("fl-form").addEventListener("input",oppdater);
  document.getElementById("fl-form").addEventListener("change",oppdater);
  oppdater();
  const btn=document.getElementById("fl-bestill");
  function lenke(){
    const v=valgt(), t=tekstEl.value.trim().toUpperCase(), antall=t.replace(/[^A-ZÆØÅ]/g,"").length;
    const tekst=`Fluffy bokstaver\nTekst: ${t}\nAntall bokstaver: ${antall}\nVariant: ${FL_TYPER[v.type]}\nFarge: ${v.farge.navn}\nPris: ${kr(flPris(antall,v.type))} + frakt\n\nØnsket leveringsdato: `;
    btn.href="/?bestilling="+encodeURIComponent(tekst)+"#bestill";
  }
  document.getElementById("fl-form").addEventListener("input",lenke);
  document.getElementById("fl-form").addEventListener("change",lenke);
  lenke();
}
