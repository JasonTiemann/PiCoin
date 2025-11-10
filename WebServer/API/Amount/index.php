<?php
    if(!isset($_POST["currency"]) || !isset($_POST["amount"]))
        exit("Missing post elements");
    
    include_once("../SQL.php");
    $sqlClient = new SQLHandler();
    
    echo $sqlClient->UpdateAmount($_POST["currency"], $_POST["amount"]);
?>