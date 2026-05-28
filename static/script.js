function toggleDarkMode(){

    document.body.classList.toggle("dark-mode");
}

const searchInput =
document.getElementById("searchInput");

if(searchInput){

    searchInput.addEventListener("keyup", function(){

        let value =
        this.value.toLowerCase();

        let cards =
        document.querySelectorAll(".task-card");

        cards.forEach(card => {

            if(card.innerText.toLowerCase().includes(value)){

                card.style.display = "";

            }else{

                card.style.display = "none";
            }
        });
    });
}