(function(){
    var lastDomChange="";

    function getLogs(){
        var xhr = new XMLHttpRequest();
        xhr.open("GET", "../PHP/GetLogs.php");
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

        setTimeout(getLogs,5000);
    }

    function writeToDom(html){
        if (lastDomChange != html){
            document.querySelector("#logContainer").innerHTML = html;
            lastDomChange = html;
        }
    }

    getLogs();

})()