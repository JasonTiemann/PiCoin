<?php

    $client = new mysqli("localhost", "u984467341_pi", "2AzBMNA@", "u984467341_PiCoin");

    if ($client->connect_error)
        exit("Failure:" . $client->connect_error);

    if ($response = $client->query("SELECT DATE_FORMAT(MAX(Updated), '%Y-%m-%d %T') AS LastDate FROM Currencies;")){

        $row = $response->fetch_assoc();
        echo $row['LastDate'];
    }else
        echo "Failure: " . $client->error;

    $client->close();
?>