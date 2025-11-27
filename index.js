const { Client, GatewayIntentBits } = require("discord.js");

// ใส่โทเคนบอทตรงนี้
const TOKEN = process.env.TOKEN;

const client = new Client({
    intents: [GatewayIntentBits.Guilds, GatewayIntentBits.GuildMessages, GatewayIntentBits.MessageContent]
});

client.on("ready", () => {
    console.log(`Bot Online As ${client.user.tag}`);
});

client.on("messageCreate", (msg) => {
    if (msg.author.bot) return;

    if (msg.content === "!ping") {
        msg.reply("Pong!");
    }
});

client.login(TOKEN);
