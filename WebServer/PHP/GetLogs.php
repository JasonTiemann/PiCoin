<?php

    $client = new mysqli("localhost", "u984467341_pi", "2AzBMNA@", "u984467341_PiCoin");

    if ($client->connect_error)
        exit("Failure:" . $client->connect_error);

    

    if ($response = $client->query("SELECT * FROM Logs ORDER BY TIME DESC LIMIT 25;")){
        $returnHTML = "";

        while ($row = $response->fetch_assoc()){
            $message = $row['LogText'];
            $time = $row['Time'];
            $returnHTML .= "<div class='logEntry'><b>${time}></b> ${message}</div>";
        }

        echo $returnHTML;

    }else
        echo "Failure: " . $client->error;


    $client->close();


?>