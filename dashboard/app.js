/*const socket = new WebSocket("ws://95.111.196.223:8003/ws/status");

socket.onmessage = function(event){

    const data = JSON.parse(event.data);

    document.getElementById("price").innerHTML=data.price;

    document.getElementById("signal").innerHTML=data.signal;

    document.getElementById("confidence").innerHTML=(data.confidence*100).toFixed(2)+" %";

    document.getElementById("position").innerHTML=data.position;

    document.getElementById("entry").innerHTML=data.entry;

    document.getElementById("tp").innerHTML=data.tp;

    document.getElementById("sl").innerHTML=data.sl;

    document.getElementById("trade").innerHTML=data.total_trade;

    document.getElementById("winrate").innerHTML=data.win_rate+" %";

    document.getElementById("pnl").innerHTML=data.total_pnl;

}*/