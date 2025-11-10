<?php
    if(!isset($_POST["currency"]) || !isset($_POST["holdPrice"]))
        exit("Missing post elements");
    
    include_once("../SQL.php");
    $sqlClient = new SQLHandler();
    
    echo $sqlClient->UpdateHoldPrice($_POST["currency"], $_POST["holdPrice"]);
?>