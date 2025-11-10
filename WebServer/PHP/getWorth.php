<?php

    $client = new mysqli("localhost", "u984467341_pi", "2AzBMNA@", "u984467341_PiCoin");

    if ($client->connect_error)
        exit("Failure:" . $client->connect_error);

    if ($response = $client->query("SELECT SUM(Amount * CurrPrice) AS Worth FROM Currencies;")){

        $row = $response->fetch_assoc();
        echo round($row['Worth'],2);
    }else
        echo "Failure: " . $client->error;

    $client->close();
?>