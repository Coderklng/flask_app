let cards = document.querySelectorAll('.card');
let img = document.querySelector(".shade");
let container = document.querySelectorAll('.container');
window.addEventListener("scroll",()=>{
  cards.forEach(contain=>{
   let containerTop = contain.getBoundingClientRect().top;
   let windowHeight = window.innerHeight;
   if(containerTop < windowHeight - 100){
     contain.classList.add("show");
   }else{
   contain.classList.remove("show");
   }
  });
});

window.addEventListener("scroll",()=>{
  let good = img.getBoundingClientRect().top;
  let windowHeight = window.innerHeight;
  if(good < windowHeight - 100){
    shade.classList.add("show-box");

  }else{
   shade.classList.remove("show-box");
  }
});
