// VERIFICAR LOGIN
function verificarLogin() {
    // Simula que esta logado
    if (localStorage.getItem("logado") !== "true") {
        localStorage.setItem("logado", "true");
    }
}

// TEMA
function alternarTema(){

    const body = document.body;

    if(body.getAttribute("data-bs-theme") === "dark"){

        body.setAttribute("data-bs-theme","light");

    }else{

        body.setAttribute("data-bs-theme","dark");

    }

}

// SAIR
function sair(){

    localStorage.getItem("logado");

    window.location.href = "../Tela_Inicial/index.html";

}