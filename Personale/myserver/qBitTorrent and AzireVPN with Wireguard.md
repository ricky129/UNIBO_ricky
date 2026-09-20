## Part 1: WireGuard & Policy Routing Configuration

Since we want to route only specific traffic through the VPN, we use **Policy Routing** (custom routing tables) instead of making the VPN the default gateway.

### 1. Install Dependencies

```bash
sudo apt update && sudo apt install wireguard resolvconf -y
```

### 2. Configure the Tunnel

Create the file `/etc/wireguard/azirevpn-se-sto.conf`. Use the `Table = 1000` parameter to prevent the VPN from taking over all system traffic.

```toml
[Interface]
PrivateKey = <YOUR_PRIVATE_KEY>
Address = 10.0.133.109/32, 2a0e:1c80:1337:1:10:0:133:109/128
DNS = 10.0.0.1
# Policy Routing: Use a custom table
Table = 1000
# Rule: If traffic comes from the VPN IP, use Table 1000
PostUp = ip -4 rule add from 10.0.133.109 table 1000; ip -6 rule add from 2a0e:1c80:1337:1:10:0:133:109 table 1000
PostDown = ip -4 rule del from 10.0.133.109 table 1000; ip -6 rule del from 2a0e:1c80:1337:1:10:0:133:109 table 1000

[Peer]
PublicKey = <AZIRE_PUBLIC_KEY>
AllowedIPs = 0.0.0.0/0, ::/0
# Use the resolved IP to avoid DNS deadlock
Endpoint = 46.227.68.35:51820
```

### 3. Secure and Start the Tunnel

```toml
sudo chmod 600 /etc/wireguard/azirevpn-se-sto.conf;
sudo wg-quick up azirevpn-se-sto;
sudo systemctl enable wg-quick@azirevpn-se-sto.
```

---

## Part 2: Port Forwarding (AzireVPN API)

Because the server is headless, we request a port via the API. The request must be forced through the VPN interface so the API recognizes you as "connected."

### 1. Generate an API Token

```bash
curl -X POST https://api.azirevpn.com/v3/tokens \
  -H "Content-Type: application/json" \
  -d '{"username": "YOUR_USER", "password": "YOUR_PASSWORD", "device_name": "myserver"}'
```

### 2. Request the Port

Using the `key` from the previous step as your `BEARER_TOKEN`

```bash
curl --interface 10.0.133.109 -X POST https://api.azirevpn.com/v3/portforwardings \
  -H "Authorization: Bearer <BEARER_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"internal_ipv4": "10.0.133.109", "expires_in": 0}'
```

*Take note of the assigned port (e.g., **52643**).*

---

## Part 3: qBittorrent Docker Deployment

To allow qBittorrent to "see" and bind to the host's VPN interface, you must use the **Host Network Mode**.

### 1. The Docker Run Command

```bash
docker run -d \
  --name=qbittorrent \
  --network host \
  -e PUID=1000 -e PGID=1000 -e TZ=Etc/UTC \
  -v /mnt/media_drive/docker/qbittorent2.old/config:/config \
  -v /mnt/media_drive/media:/downloads \
  --restart unless-stopped \
  lscr.io/linuxserver/qbittorrent:latest
```

### 2. Reset WebUI Password (If Locked)

If you cannot log in with `admin/adminadmin`:

1. Stop container: `docker stop qbittorrent`;
2. Open `/config/qBittorrent/qBittorrent.conf`;
3. Delete lines `WebUI\Password_PBKDF2` and `WebUI\Password_BCrypt`;
4. Restart container: `docker start qbittorrent`.

---

## Part 4: Final WebUI Binding (The "Killswitch")

This is the most critical step to ensure your real IP never leaks.

1. **Access WebUI**: `http://<SERVER_IP>:8081`;
2. **Bind Interface**: Go to **Tools > Options > Advanced**. Set **Network Interface** to `azirevpn-se-sto`;
3. **Bind IP**: Set **Optional IP address to bind to** to `10.0.133.109`;
4. **Set Port**: Go to **Connection**. Set **Port for incoming connections** to your assigned port (**52643**);
5. **Disable UPnP**: Uncheck "Use UPnP / NAT-PMP".

---

## Part 5: Verification Commands

Run these from your server terminal to confirm the "Split" is working:

- **Check Host IP (Should be ISP)**: `curl https://ifconfig.me`;
- **Check VPN IP (Should be Azire)**: `curl --interface 10.0.133.109 https://ifconfig.me`;
- **Check Port Status**: `curl --interface 10.0.133.109 https://api.azirevpn.com/v3/portforwardings/check/52643`.

> Note on Storage: Always ensure your RAID is mounted at /mnt/media_drive before starting the Docker container to avoid data being written to your OS drive.
>