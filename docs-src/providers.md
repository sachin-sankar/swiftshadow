# Providers

Swiftshadow is a service that provides a range of proxies to users who require online privacy and security. These proxies are sourced from free proxy lists.

I want to take a moment to express gratitude to the providers mentioned below for generously supplying us with free proxy lists.

1. **Monosans**  
   GitHub: [monosans/proxy-list](https://github.com/monosans/proxy-list)

2. **TheSpeedX**  
   GitHub: [TheSpeedX/PROXY-List](https://github.com/TheSpeedX/PROXY-List)

3. **GoodProxy**  
   GitHub: [yuceltoluyag/GoodProxy](https://github.com/yuceltoluyag/GoodProxy)

4. **MuRongPIG**  
   GitHub: [MuRongPIG/Proxy-Master](https://github.com/MuRongPIG/Proxy-Master)

5. **KangProxy**  
   GitHub: [officialputuid/KangProxy](https://github.com/officialputuid/KangProxy)

6. **Mmpx12**  
   GitHub: [mmpx12/proxy-list](https://github.com/mmpx12/proxy-list)

7. **Anonym0usWork1221**  
   GitHub: [Anonym0usWork1221/Free-Proxies](https://github.com/Anonym0usWork1221/Free-Proxies)

8. **ProxySpace**  
   GitHub: [proxyspace/proxyspace](https://github.com/proxyspace/proxyspace)

9. **ProxyScrape**

10. **OpenProxyList**

## Optional Authenticated Fallback

Public free proxy lists often expire quickly or get rate-limited by stricter targets. When `ProxyInterface` raises `ValueError` or returns blocked endpoints, you can pair it with an optional authenticated residential gateway via environment variables — see [Using Authenticated Fallback](Getting%20Started/Using-Authenticated-Fallback.md) and `examples/proxy302_fallback.py`.
