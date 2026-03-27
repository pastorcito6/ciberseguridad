document.getElementById('btn-register').addEventListener("click", register);

function register(){

    const name = document.getElementById("user-name").value;
    const email = document.getElementById("user-email").value;
    const password = document.getElementById("user-password").value;
    const repeatpassword = document.getElementById("user-repeat-password").value;

    // VALIDACIÓN DE CAMPOS VACÍOS
    if(!name || !email || !password || !repeatpassword){
        Swal.fire({
            title: "Error",
            text: "Todos los campos son obligatorios",
            icon: "error"
        });
        return;
    }

    if(password != repeatpassword) {
        Swal.fire({
        title: "Error",
        text: "Las contraseñas no coinciden",
        icon: "error",
        draggable: true
    });
        // alert("Las contraseñas no coinciden");
        return;

        // sweetalert//
    }

    //  VALIDACIÓN BÁSICA DE EMAIL
    if(!email.includes("@")){
        Swal.fire({
            title: "Error",
            text: "Correo electrónico inválido",
            icon: "error"
        });
        return;
    }

    const data = {
        name: document.getElementById("user-name").value,
        email: document.getElementById("user-email").value,
        password: document.getElementById("user-password").value,
       
    }
    //endpoint
    fetch('/api/users', {
        method:"POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data)
    }). then(response => response.json())
    .then(result => {
       if(result.success) {

        //  CAMBIO A SWEETALERT
        Swal.fire({
            title: "Éxito",
            text: "Usuario se guardó correctamente",
            icon: "success"
        });

        // alert("Usuario se guardó correctamente");

       }else {

        Swal.fire({
            title: "Error",
            text: result.message,
            icon: "error"
        });

        // alert(result.message);
       } 
    })
    .catch(error => {
        console.error(error);

        Swal.fire({
            title: "Error",
            text: "Error en el servidor",
            icon: "error"
        });
    })
}