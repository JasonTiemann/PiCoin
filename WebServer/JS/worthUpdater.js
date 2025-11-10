(function(){

    function getWorth(){
        var xhr = new XMLHttpRequest();
        xhr.open("GET", "../PHP/getWorth.php");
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

        setTimeout(getWorth,5000);
    }

    function writeToDom(value){
        parsedValue = parseFloat(value);
        document.querySelector("#worthValue").innerText = parsedValue;
        document.querySelector("#gainValue").innerText = (parsedValue - 2625).toFixed(2);
    }

    getWorth();

})()