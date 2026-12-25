(function(){
  var d=window.KATEGORI; if(!d) return;
  var $=function(id){return document.getElementById(id)};
  document.title=d.judul+" – Desa Bolon";
  document.body.className="theme-"+d.kunci;
  $("badge").textContent="TONG "+d.warna.toUpperCase();
  $("bin").textContent=d.ikon;
  $("judul").textContent=d.judul;
  $("deskripsi").textContent=d.penjelasan;
  function grid(id,items){
    $(id).innerHTML=items.map(function(i){return '<li><span class="ic" aria-hidden="true">'+i[0]+'</span>'+i[1]+'</li>'}).join("");
  }
  grid("boleh",d.boleh); grid("jangan",d.jangan);
  $("tips").innerHTML=d.tips.map(function(t){return "<li>"+t+"</li>"}).join("");
  if(d.catatan){$("catatan").textContent=d.catatan}else{$("catatan").hidden=true}
  var nav=[["residu","Merah – Residu"],["anorganik","Kuning – Anorganik"],["organik","Hijau – Organik"]];
  $("lain").innerHTML=nav.filter(function(n){return n[0]!==d.kunci}).map(function(n){return '<a class="'+n[0]+'" href="../'+n[0]+'/">'+n[1]+'</a>'}).join("");
})();
