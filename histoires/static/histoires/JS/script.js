document.addEventListener("DOMContentLoaded",()=>{


console.log("Application chargée");


/* Animation des cartes */

const cards=document.querySelectorAll(".card");


cards.forEach(card=>{


card.addEventListener("mouseenter",()=>{

card.style.transform="scale(1.03)";

});


card.addEventListener("mouseleave",()=>{

card.style.transform="scale(1)";

});


});




/* Confirmation avant suppression */

const deleteButtons=document.querySelectorAll(".delete");


deleteButtons.forEach(btn=>{


btn.addEventListener("click",(e)=>{


let confirmation=confirm(
"Voulez-vous vraiment supprimer cette histoire ?"
);


if(!confirmation){

e.preventDefault();

}


});


});





});