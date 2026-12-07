(function(){
  const root=document.getElementById('adventure'); if(!root) return;
  const steps=root.querySelectorAll('.adventure-step');
  const resultEl=document.getElementById('adventureResult');
  const resultText=document.getElementById('adventureText');
  const restartBtn=document.getElementById('adventureRestart');
  const answers={};

  function showStep(n){
    steps.forEach(s=>s.hidden=true);
    const step=root.querySelector(`[data-step-content="${n}"]`);
    if(step) step.hidden=false;
    root.dataset.step=String(n);
  }
  function buildRec(){
    const u=answers['1'], af=answers['2'], pr=answers['3'];
    let fac,prod,cons;
    if(u==='40k'){
      if(af==='orden'){fac='los Ultramarines';prod='Combat Patrol: Space Marines';cons='Versátil y perdonadora.';}
      else if(af==='caos'){fac='la Death Guard';prod='Combat Patrol: Death Guard';cons='Esquema fácil y ejército resistente.';}
      else {fac='los Tiránidos';prod='Caja Leviatán';cons='La puerta de entrada oficial al hobby.';}
    }else{
      if(af==='orden'){fac='los Stormcast Eternals';prod='Caja Skaventide';cons='Dos ejércitos en una caja.';}
      else if(af==='caos'){fac='los Skaven';prod='Caja Skaventide';cons='Muchas minis por euro.';}
      else {fac='los Orruk Warclans';prod='Combat Patrol: Orruk Warclans';cons='Cuerpo a cuerpo brutal.';}
    }
    const extra = pr==='barato'?'Búscala de segunda mano: ahorrarás un 30-40%.':pr==='alto'?'Añade una caja de pinturas Citadel (~60 €).':'';
    return `Te recomendamos empezar por ${fac}. Tu mejor compra es "${prod}". ${cons} ${extra}`;
  }
  function showResult(){
    steps.forEach(s=>s.hidden=true);
    resultEl.hidden=false;
    resultText.textContent=buildRec();
  }
  root.querySelectorAll('.option-card').forEach(b=>{
    b.addEventListener('click',()=>{
      const step=b.closest('[data-step-content]').dataset.stepContent;
      answers[step]=b.dataset.value;
      const next=b.dataset.next;
      if(next) showStep(next);
      else if(b.hasAttribute('data-finish')) showResult();
    });
  });
  if(restartBtn) restartBtn.addEventListener('click',()=>{
    Object.keys(answers).forEach(k=>delete answers[k]);
    resultEl.hidden=true; showStep(1);
  });
})();
