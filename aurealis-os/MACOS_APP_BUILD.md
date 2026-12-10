# macOS App bundle builder

On macOS Catalina, run:

    cd ~/ultima-cloud
    git pull
    cd aurealis-os
    chmod +x build-macos-app.command install-macos.command
    ./build-macos-app.command

This uses the macOS built-in osacompile utility to create ~/Applications/AUREALIS OS.app. It is a small AppleScript launcher wrapper around the loopback web app, not a fully native WKWebView application. Launch it from Applications. It opens an app-style browser window when Chrome is installed; closing that window returns to the normal desktop. The local HTTP server remains running until the user stops it or logs out. Code signing/notarization is not configured.
