# Device support matrix

| Device | First-release route | Offline behavior |
|---|---|---|
| macOS Catalina 10.15.8 | Local Python launcher; browser UI | Cached local shell while local server runs |
| Windows 10/11 | PowerShell local launcher | Cached shell after first load |
| Linux | Bash local launcher | Cached shell after first load |
| Android | HTTPS PWA; browser install prompt | Cached shell after first load |
| iPhone/iPad | HTTPS Safari → Share → Add to Home Screen | Cached shell with iOS storage lifecycle limits |

This is a responsive web app shell, not a bootable operating system image. Native system services, full filesystem access, arbitrary terminal execution, always-on background processing and local LLM inference require separate signed native components and OS-specific permissions. Mobile background execution is controlled by iOS/Android and cannot be guaranteed by a PWA.

A shared cross-device workspace needs an authenticated sync service. This first version intentionally keeps notes and app links in each browser profile and does not transmit them to a server.
