const NeofitoStorage = (() => {
  const P='neofito_', K={F:P+'favorites',R:P+'reading_list',RR:P+'reading_read',C:P+'compare_list'};
  const getA=k=>{ try{ return JSON.parse(localStorage.getItem(k)||'[]'); }catch{ return []; } };
  const setA=(k,a)=>{ try{ localStorage.setItem(k,JSON.stringify(a)); }catch{} };
  const toggle=(k,v)=>{ const a=getA(k), i=a.indexOf(v); if(i===-1) a.push(v); else a.splice(i,1); setA(k,a); return i===-1; };
  const remove=(k,v)=>setA(k,getA(k).filter(x=>x!==v));
  return {
    KEYS:K,
    getFavorites:()=>getA(K.F), toggleFavorite:s=>toggle(K.F,s), isFavorite:s=>getA(K.F).includes(s),
    getReadingList:()=>getA(K.R), toggleReading:s=>toggle(K.R,s), isReading:s=>getA(K.R).includes(s),
    markAsRead:s=>{ const r=getA(K.RR); if(!r.includes(s)) r.push(s); setA(K.RR,r); },
    unmarkAsRead:s=>remove(K.RR,s), isRead:s=>getA(K.RR).includes(s),
    getCompareList:()=>getA(K.C),
    addCompare:s=>{ const a=getA(K.C); if(a.includes(s)||a.length>=3) return false; a.push(s); setA(K.C,a); return true; },
    removeCompare:s=>remove(K.C,s), clearCompare:()=>setA(K.C,[]),
  };
})();
window.NeofitoStorage = NeofitoStorage;
