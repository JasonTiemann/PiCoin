<?php

    $client = new mysqli("localhost", "u984467341_pi", "2AzBMNA@", "u984467341_PiCoin");

    if ($client->connect_error)
        die("Failure:" . $client->connect_error);

    

    if ($response = $client->query("SELECT * FROM Currencies ORDER BY (Amount * CurrPrice) DESC;")){
        $returnHTML = "";

        while ($row = $response->fetch_assoc()){
            $currency = $row['Name'];
            $amount = $row['Amount'];
            $currPrice = $row['CurrPrice'];
            $holdPrice = $row['HoldPrice'];
            $percentDiff = round((((float)$currPrice/(float)$holdPrice) - 1) * 100,2);
            $percentPlus = $percentDiff > 0 ? '+' : ''; 
            $worth = round($amount * $currPrice,2);
            if ($currency == "USD"){
                $returnHTML .= "
                    <div class='currencyBox' id='${currency}Box'>
                        <h3>${currency}</h3>
                        <div class='infoContainer'>
                            <div id='${currency}_Amount'>
                                <h5>Held</h5>
                                ${amount} <b>${currency}</b>
                            </div>
                        </div>
                    </div>
                ";
            }else{
                $returnHTML .= "
                    <div class='currencyBox' id='${currency}Box'>
                        <h3>${currency}</h3>
                        <div class='infoContainer'>
                            <div id='${currency}_Amount'>
                                <h5>Held</h5>
                                ${amount} <b>${currency}</b>
                            </div>
                            <div id='${currency}_Percent'>
                                <h5>Diff</h5>
                                ${percentPlus}${percentDiff}%
                            </div>
                            <div id='${currency}_CurrPrice'>
                                <h5>Current Price</h5>
                                \$${currPrice}
                            </div>
                            <div id='${currency}_HoldPrice'>
                                <h5>Held Price</h5>
                                \$${holdPrice}
                            </div>
                            <div id='${currency}_HoldPrice'>
                                <h5>Worth</h5>
                                \$${worth}
                            </div>
                        </div>
                    </div>
                ";
            }
        }

        echo $returnHTML;

    }else
        echo "Failure: " . $client->error;


    $client->close();


?>