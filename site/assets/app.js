(function(){
  var d=window.KATEGORI; if(!d) return;
  var $=function(id){return document.getElementById(id)};
  var icon=function(n){return '<svg class="icon" aria-hidden="true"><use href="../assets/icons.svg#'+n+'"/></svg>'};
  document.title=d.judul+" – Desa Bolon";
  $("badge").textContent="Tong "+d.warna;
  $("bin").innerHTML=icon(d.ikon);
  $("judul").textContent=d.judul;
  $("crumb").textContent=d.judul;
  $("deskripsi").textContent=d.penjelasan;
  function list(id,items){
    $(id).innerHTML=items.map(function(i){return '<li>'+icon(i[0])+'<span>'+i[1]+'</span></li>'}).join("");
  }
  list("boleh",d.boleh); list("jangan",d.jangan);
  $("tips").innerHTML=d.tips.map(function(t){return "<li><span>"+t+"</span></li>"}).join("");
  if(d.catatan){$("catatan-teks").textContent=d.catatan}else{$("catatan").hidden=true}
  var nav=[["residu","Merah – Residu"],["anorganik","Kuning – Anorganik"],["organik","Hijau – Organik"]];
  $("lain").innerHTML=nav.filter(function(n){return n[0]!==d.kunci}).map(function(n){return '<a class="'+n[0]+'" href="../'+n[0]+'/">'+n[1]+'</a>'}).join("");
})();
