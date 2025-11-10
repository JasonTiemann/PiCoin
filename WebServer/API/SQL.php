<?php
    class SQLHandler {
        private $sqlClient = null;

        public function __construct() {
            $this->sqlClient = new mysqli("localhost", "u984467341_pi", "2AzBMNA@", "u984467341_PiCoin");

            if ($this->sqlClient->connect_error) 
                exit("Connection to database failed: " . $this->sqlClient->connect_error);
        }

        public function UpdateCurrPrice(string $currency, float $currPrice){
            $currency = str_replace("'","",$currency);

            $response = $this->sqlClient->query("
                IF EXISTS (SELECT 1 FROM Currencies WHERE Name = '${currency}') THEN
                    UPDATE Currencies SET CurrPrice = ${currPrice}, Updated = convert_tz(current_timestamp(),@@session.time_zone,'-05:00') WHERE Name = '${currency}';
                ELSE
                    INSERT INTO Currencies (Name,CurrPrice,Updated) VALUES ('${currency}', ${currPrice}, convert_tz(current_timestamp(),@@session.time_zone,'-05:00'));
                END IF
            ");

            if ($response)
                return "Success";
            else
                return "Failure: " . $this->sqlClient->error;
        }

        public function UpdateHoldPrice(string $currency, float $holdPrice){
            $currency = str_replace("'","",$currency);

            $response = $this->sqlClient->query("
                IF EXISTS (SELECT 1 FROM Currencies WHERE Name = '${currency}') THEN
                    UPDATE Currencies SET HoldPrice = ${holdPrice}, Updated = convert_tz(current_timestamp(),@@session.time_zone,'-05:00') WHERE Name = '${currency}';
                ELSE
                    INSERT INTO Currencies (Name,HoldPrice,Updated) VALUES ('${currency}', ${holdPrice}, convert_tz(current_timestamp(),@@session.time_zone,'-05:00'));
                END IF
            ");

            if ($response)
                return "Success";
            else
                return "Failure: " . $this->sqlClient->error;
        }


        public function UpdateAmount(string $currency, float $amount){
            $currency = str_replace("'","",$currency);

            $response = $this->sqlClient->query("
                IF EXISTS (SELECT 1 FROM Currencies WHERE Name = '${currency}') THEN
                    UPDATE Currencies SET Amount = ${amount}, Updated = convert_tz(current_timestamp(),@@session.time_zone,'-05:00') WHERE Name = '${currency}';
                ELSE
                    INSERT INTO Currencies (Name,Amount,Updated) VALUES ('${currency}', ${amount}, convert_tz(current_timestamp(),@@session.time_zone,'-05:00'));
                END IF
            ");

            if ($response)
                return "Success";
            else
                return "Failure: " . $this->sqlClient->error;
        }


        public function InsertLog($message){

            $sql = $this->sqlClient->prepare("INSERT INTO Logs (LogText, Time) VALUES (?, convert_tz(current_timestamp(),@@session.time_zone,'-05:00'));");
            
            if (!$sql)
                return "Prepare Failed: " . $this->sqlClient->error;

            if (!$sql->bind_param("s",$message))
                return "Bind Failed: " + $sql->error;

            if ($sql->execute())
                return "Success";
            else
                return "Execution Failure: " . $sql->errno . " - " . $sql->error;
        }

        public function Close(){
            $this->sqlClient->Close();
        }
    }
?>