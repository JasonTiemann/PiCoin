<head>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <link rel="stylesheet" href="index.css?v=1.13">
    <script>var pauseJS = false;</script>
</head>
<body>
    <h1>PiCoin Dashboard</h1>
    <div id="totalsContainer">
        <div class="totalBox"><b>Worth:</b> $<span id="worthValue"></span></div>
        <div class="totalBox"><b>Gain:</b> $<span id="gainValue"></span></div>
    </div>
    <div id="errorBox">Pi Offline Since <span id="offlineTime"></span></div>
    <div id="currencyContainer"></div>
    <div id="logContainer"></div>
    <script src="./JS/CurrencyInfoUpdater.js?v=1.2"></script>
    <script src="./JS/LogUpdater.js?v=1.2"></script>
    <script src="./JS/worthUpdater.js?v=1.2"></script>
    <script src="./JS/offlineUpdater.js?v=1.2></script>
</body>