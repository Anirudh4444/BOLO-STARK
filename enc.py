        f = Fernet(token)
        decrypted_password = f.decrypt(encrypted_password)