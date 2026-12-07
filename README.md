# TLS Socket Lab

A TCP client and server re-implemented over TLS sockets, written for a networking course at SAIT, with a packet capture showing what the handshake looks like on the wire.

## What's here

| File | What it is |
|---|---|
| `tslserver.py` | TLS server, wrapping a TCP socket with an SSL context |
| `tlsclient.py` | TLS client that connects to it |
| `server.crt` | Self-signed certificate used for the lab |
| `phase2capture.pcapng` | Wireshark capture of the TLS session |

## The point of the exercise

The starting point was a plain TCP client and server. Re-implementing the same thing over TLS shows what the extra layer actually buys and what it costs: a handshake before any application data moves, certificate exchange, cipher suite negotiation, and from that point on a channel an observer on the path can see the shape of but not the contents of.

The capture is the interesting part. In `phase2capture.pcapng` you can follow Client Hello, Server Hello and the certificate exchange in clear text, and then watch the application data turn into opaque records once the handshake completes.

## Running it

Requires Python 3. The `ssl` module is in the standard library.

```bash
python tslserver.py      # in one terminal
python tlsclient.py      # in another
```

The included certificate is a throwaway self-signed one generated for this lab and is not used anywhere else. To generate your own:

```bash
openssl req -x509 -newkey rsa:2048 -nodes -keyout server.key -out server.crt -days 365
```
