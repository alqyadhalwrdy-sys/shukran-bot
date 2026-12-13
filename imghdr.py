def what(filename, h=None):
    if h is None:
        try:
            with open(filename, 'rb') as f:
                h = f.read(32)
        except Exception:
            return None
    if h.startswith(b'\xff\xd8\xff'):
        return 'jpeg'
    if h.startswith(b'\x89PNG\r\n\x1a\n'):
        return 'png'
    if h.startswith(b'GIF87a') or h.startswith(b'GIF89a'):
        return 'gif'
    if h.startswith(b'BM'):
        return 'bmp'
    if h.startswith(b'RIFF') and h[8:12] == b'WEBP':
        return 'webp'
    return None

def test(*args, **kwargs):
    return what(*args, **kwargs)
