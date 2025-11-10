<?php
    if(!isset($_POST["currency"]) || !isset($_POST["currPrice"]))
        exit("Missing post elements");
    
    include_once("../SQL.php");
    $sqlClient = new SQLHandler();
    
    echo $sqlClient->UpdateCurrPrice($_POST["currency"], $_POST["currPrice"]);
?>