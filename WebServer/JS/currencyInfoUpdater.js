(function(){

    var lastDomChange = "";

    function getCurrencyInfo(){
        var xhr = new XMLHttpRequest();
        xhr.open("GET", "../PHP/GetCurrencyInfo.php");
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

        setTimeout(getCurrencyInfo,5000);
    }

    function writeToDom(html){
        if (lastDomChange != html){
            document.querySelector("#currencyContainer").innerHTML = html;
            lastDomChange = html;
        }
    }

    getCurrencyInfo();

})()