(function(){

    var lastTime = null;

    function getOffline(){
        var xhr = new XMLHttpRequest();
        xhr.open("GET", "../PHP/getOffline.php");
        xhr.send(null);

        if (pauseJS)
            return;

        xhr.onload = () => {
            if (xhr.status == 200) {
                if (xhr.responseText.startsWith("Failure:"))
                    console.log(xhr.responseText);
                else
                    writeToDom(xhr.responseText);
            }
        }

        setTimeout(getOffline,5000);
    }

    function writeToDom(value){
        parsedValue = new Date(value);
        if (lastTime != value){
            var div = document.querySelector("#errorBox");
            var span = document.querySelector("#offlineTime");
            if (new Date(Date.now() - 5*60000) > parsedValue){
                div.classList.add("show");
                span.innerText = value;
            }else{
                div.classList.remove("show");
            }
            
            lastTime = value;
        }
    }

    getOffline();

})()