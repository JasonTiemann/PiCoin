<?php
    if(!isset($_POST["message"]))
        exit("Missing post elements");
    
    include_once("../SQL.php");
    $sqlClient = new SQLHandler();
    
    echo $sqlClient->InsertLog($_POST["message"]);
?>