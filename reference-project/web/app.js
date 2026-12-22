'use strict';
const $ = id => document.getElementById(id);
const strings = {
 pt:{lab:'LABORATÓRIO LOCAL',headline:'Experimente uma compra.',intro:'Escolha um produto, simule o pagamento e veja como a API trata uma tentativa repetida.',catalog:'Catálogo',qty:'Quantidade',fulfillment:'Entrega ou retirada',pickup:'Retirada',delivery:'Entrega',fee:'Frete',total:'Total',payment:'Resultado do pagamento simulado',approve:'Aprovado',decline:'Recusado',buy:'Finalizar compra',retry:'Repetir requisição',conflict:'Testar conflito',evidence:'Evidências da API',evidenceDesc:'Resposta real do servidor Java. Não é uma simulação visual.',requests:'Requisições nesta tela',orders:'Tentativas registradas no servidor',response:'Última resposta HTTP',note:'O reenvio deve manter o mesmo resultado. Um carrinho diferente com a mesma chave deve ser rejeitado.',disclaimer:'Dados fictícios. Não há cobrança, persistência ou agentes de IA conectados nesta versão.',loading:'Carregando catálogo...',ready:'Pronto para simular',approved:'Pagamento aprovado',declined:'Pagamento recusado',conflicted:'Conflito rejeitado (HTTP 409)',invalid:'Requisição inválida',offline:'Não foi possível conectar ao servidor',headphones:'Fones de ouvido',keyboard:'Teclado',mouse:'Mouse'},
 en:{lab:'LOCAL LAB',headline:'Try a purchase.',intro:'Choose a product, simulate payment and see how the API handles a repeated request.',catalog:'Catalog',qty:'Quantity',fulfillment:'Fulfillment',pickup:'Pickup',delivery:'Delivery',fee:'Delivery fee',total:'Total',payment:'Simulated payment outcome',approve:'Approved',decline:'Declined',buy:'Place order',retry:'Retry request',conflict:'Test conflict',evidence:'API evidence',evidenceDesc:'Actual response from the Java server, not a visual simulation.',requests:'Requests on this screen',orders:'Attempts recorded on server',response:'Latest HTTP response',note:'A retry must keep the original result. A different cart with the same key must be rejected.',disclaimer:'Fictional data. No real charge, persistence or AI agents connected in this version.',loading:'Loading catalog...',ready:'Ready to simulate',approved:'Payment approved',declined:'Payment declined',conflicted:'Conflict rejected (HTTP 409)',invalid:'Invalid request',offline:'Could not connect to the server',headphones:'Headphones',keyboard:'Keyboard',mouse:'Mouse'}
};
let lang='pt', products=[], fulfillment=[], selected='', last=null, count=0, busy=false, state='loading', stateClass='';
const tr=k=>strings[lang][k];
const money=cents=>new Intl.NumberFormat(lang==='pt'?'pt-BR':'en-US',{style:'currency',currency:'BRL'}).format(cents/100);
function renderStatus(){ $('status').textContent=tr(state); $('status').className='status '+stateClass; }
function quantity(){ const n=Number($('quantity').value); return Number.isInteger(n)&&n>=1&&n<=5?n:null; }
function controls(){ $('purchase').disabled=busy||!selected||quantity()===null||!selectedFee(); $('fulfillment').disabled=busy||fulfillment.length===0; $('retry').disabled=busy||!last; $('conflict').disabled=busy||!last; }
function selectedFee(){return fulfillment.find(item=>item.code===$('fulfillment').value);}
function total(){ const p=products.find(p=>p.sku===selected), fee=selectedFee(); $('delivery-fee').textContent=fee?money(fee.cents):'...'; $('total').textContent=p&&fee&&quantity()!==null?money(p.cents*quantity()+fee.cents):'...'; controls(); }
function renderCatalog(){
 $('catalog').replaceChildren();
 for(const p of products){
  const b=document.createElement('button'); b.type='button'; b.dataset.sku=p.sku; b.setAttribute('aria-pressed',String(p.sku===selected));
  const name=document.createElement('span'); name.textContent=tr(p.sku); const price=document.createElement('strong'); price.textContent=money(p.cents); b.append(name,price);
  b.onclick=()=>{selected=p.sku; for(const item of $('catalog').children)item.setAttribute('aria-pressed',String(item.dataset.sku===selected)); total();}; $('catalog').append(b);
 }
 total();
}
function translate(){ document.documentElement.lang=lang==='pt'?'pt-BR':'en'; document.querySelectorAll('[data-i]').forEach(el=>el.textContent=tr(el.dataset.i)); $('language').textContent=lang==='pt'?'EN':'PT'; $('language').setAttribute('aria-label',lang==='pt'?'English':'Português'); $('catalog').setAttribute('aria-label',tr('catalog')); renderCatalog(); renderStatus(); }
$('language').onclick=()=>{lang=lang==='pt'?'en':'pt'; translate();};
$('quantity').oninput=total;
$('fulfillment').onchange=total;
async function send(payload){
 busy=true; controls(); $('requests').textContent=String(++count);
 try{
  const response=await fetch('/api/checkout',{method:'POST',body:new URLSearchParams(payload)});
  const result=await response.json(); $('response').textContent='HTTP '+response.status+'\n'+JSON.stringify(result,null,2);
  if(response.ok){$('orders').textContent=String(result.orderCount); state=result.status==='APPROVED'?'approved':'declined'; stateClass=result.status==='APPROVED'?'ok':'bad';}
  else{state=response.status===409?'conflicted':'invalid';stateClass='bad';}
 }catch(e){state='offline';stateClass='bad'; $('response').textContent='Network error';}
 finally{busy=false;renderStatus();controls();}
}
$('purchase').onclick=()=>{if(!selected||quantity()===null||!selectedFee()||busy)return; last={key:crypto.randomUUID(),sku:selected,quantity:String(quantity()),outcome:$('outcome').value,fulfillment:$('fulfillment').value};send(last);};
$('retry').onclick=()=>{if(last&&!busy)send(last);};
$('conflict').onclick=()=>{if(last&&!busy)send({...last,quantity:last.quantity==='5'?'4':'5'});};
async function start(){try{const [r,f]=await Promise.all([fetch('/api/catalog'),fetch('/api/fulfillment')]);if(!r.ok||!f.ok)throw Error();products=await r.json();fulfillment=await f.json();selected=products[0].sku;state='ready';translate();}catch(e){state='offline';stateClass='bad';renderStatus();}}
translate();start();
