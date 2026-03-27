document.getElementById('btn-sigin').addEventListener("click", login);

function login(){
const email = document.getElementById("user-email").value;
    const password = document.getElementById("user-password").value;

    if(email === "" || password === "") {
        alert("Debe ingresar su correo electrónico");
        // todo: completar con sweetalert
        return; // 
    }

    if(password === "") {
        alert("Debe ingresar su contraseña");
        // todo: completar con sweetalert
        return; // 
    }

    const data = {
        email: email,
        password: password
    }

    fetch('/api/login', {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data)
    }).then(response => response.json())
    .then(result => {
        if(result.success) {
            // 
            if(result.redirect){
                window.location.href = result.redirect;
            } else {
                window.location.href = "/welcome";
            }
        } else {
            alert(result.message || "sus datos de acceso no son correctos");
            // todo: completar con sweetalert
        }
})
    .catch(error => {
        console.error(error);
    })
}