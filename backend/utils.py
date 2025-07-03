from pathlib import Path
import subprocess

def generate_ssh_keypair(username):
    Path("ssh_keys").mkdir(exist_ok=True)
    private_key = f"ssh_keys/{username}"
    public_key = f"ssh_keys/{username}.pub"

    if not Path(private_key).exists():
        subprocess.run([
            "ssh-keygen", "-t", "rsa", "-b", "2048",
            "-f", private_key, "-N", ""
        ])
    return private_key 
    