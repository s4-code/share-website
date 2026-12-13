# Share Website 🌐

A simple Python tool that allows you to share a local website or directory over the internet using Python's built-in HTTP server and Cloudflare Quick Tunnels.

The tool automatically starts a local HTTP server and creates a temporary public URL using Cloudflare Tunnel.

## ✨ Features

- Share local website directories over the internet.
- Automatically starts a Python HTTP server.
- Creates a temporary public URL using Cloudflare Tunnel.
- Extracts and displays the generated `.trycloudflare.com` URL.
- Simple command-line interface.
- No need to configure port forwarding or router settings.

## ⚙️ Requirements

Before using this tool, make sure you have:

- Python 3 installed.
- Cloudflared installed and accessible from your terminal.
- An internet connection.

### Install Cloudflared

Download Cloudflared from the official Cloudflare website:

https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/downloads/

Verify the installation:

```bash
cloudflared --version
```

## 📥 Installation

Clone the repository:

```bash
git clone https://github.com/USERNAME/share-website.git
```

Navigate to the project directory:

```bash
cd share-website
```

No additional Python packages are required.

## 🚀 Usage

Run the script using the `--folder` or `-f` argument:

```bash
python3 share_website.py --folder /path/to/website
```

Or use the short option:

```bash
python3 share_website.py -f /path/to/website
```

### Example

```bash
python3 share_website.py -f ./my-website
```

After execution, the tool will:

1. Start a local HTTP server on port `8080`.
2. Create a Cloudflare Quick Tunnel.
3. Extract the generated public URL.
4. Display the URL in your terminal.

Example output:

```text
https://example-name.trycloudflare.com
```

You can now share this URL with others to access your website.

## 🔍 How It Works

The script uses three main components:

| Component | Purpose |
|---|---|
| `http.server` | Hosts the local directory on port 8080. |
| `threading` | Runs the local server and tunnel in separate threads. |
| `cloudflared` | Creates a temporary public tunnel to the local server. |

### Workflow

```text
Local Website Directory
         |
         v
  Python HTTP Server
      Port 8080
         |
         v
  Cloudflare Tunnel
         |
         v
  Temporary Public URL
         |
         v
   Share Your Website
```

## ⚠️ Important Notes

- The generated URL is temporary and may change every time you run the tool.
- The tunnel requires an active internet connection.
- The tool currently uses port `8080`.
- Anyone with the public URL may be able to access the shared content.
- Only share directories containing files you intend to make public.
- This project is intended for temporary sharing and testing, not production hosting.

## 🛠️ Limitations

This is a simple early version. Some features are not implemented yet:

- Automatic shutdown and cleanup.
- Custom port configuration.
- Better error handling.
- Support for selecting a specific HTML file.

## 📄 License

This project is open-source. You can modify and use it for personal and educational purposes.

---

**Made with Python 🐍**
