#!/usr/bin/env python3.12
# Mode60
# ======================================================================================================================
# Title.............: 'Super DuckHunt'
# Filename..........: duckhunt.py
# Version...........: 1.9.9 (v1.1.4 ported to zcore) prototype for 2.0.0
# Author............: Mode60
# Description.......: zCore plugin adaptation of Super DuckHunt Bot. '' Super DuckHunt II '' prototype
# Remarks...........: This is the second version generation of the Super DuckHunt IRC bot series.
# ======================================================================================================================
# Port Notes: Some things from the original Super DuckHunt just won't work with zCore. This was expected.
#             Some functions/features had to be rewritten. Other functions/features were modified from their
#             original form in v1.1.4
#             The port's aspiration is to be similar to v1.1.4 but with zcore capabilities of multi-net/chan
#             v1.9.9 will consist of the ported v1.1.4, with some improvements and include i18n support
# ###############################################
# add code to check for case sensative nicknames
# (this is a result of fixing topduck bugs)
# ###############################################

import sys_zcore as pc
import asyncio
import logging
import threading  # for duck timer
from configparser import RawConfigParser  # For TopDuck and other score keeping

rdata = {}  # main data map

# set up logging -------------------------------------------------------------------------------------------------------
logging.basicConfig(filename='./zcorelog.txt', level=logging.DEBUG)  # For debug logging
rdata['debuglog'] = 'on'  # turn 'on' for testing, otherwise 'off'

# zCore plugin check
def plugin_chk_():
    return True

# zCore system req check
def system_req_():
    return 'sys_zcore'

# Exit plugin
def plugin_exit_():
    global rdata

    mprint(f'Shutting down...')
    rdata = {}
    return

# Main print
def mprint(string):
    global rdata

    # printing to screen
    if rdata['moduleprint'] is True:
        print(f'[DuckHunt] * {string}')

    # debug logging
    if rdata['debuglog'] == 'on':
        logging.debug(f'[DuckHunt] * {string}')
    return

# Module init (start up)
def plugin_init_():
    global rdata

    rdata['ptitle'] = 'Super DuckHunt'
    rdata['pversion'] = '1.9.9'  # This is v1.1.4 ported to zCore, the prototype for 2.0.0
    rdata['pauthor'] = 'Mode60/Neo_Nemesis'
    rdata['pweb'] = 'https://github.com/m0de-60/super-duckhunt'
    rdata['mreqver'] = '0.1x'
    rdata['moduleprint'] = True
    rdata['serverlist'] = pc.cnfread('duckhunt.cnf', 'duckhunt', 'serverlist').lower()
    rdata['server'] = rdata['serverlist'].split(',')

    for x in range(len(rdata['server'])):
        server = rdata['server'][x]
        rdata[server, 'channels'] = pc.cnfread('duckhunt.cnf', server, 'channels').lower()
        rdata[server, 'channel'] = rdata[server, 'channels'].split(',')
        rdata[server, 'botname'] = pc.cnfread('zcore.cnf', server, 'botname')
        for z in range(len(rdata[server, 'channel'])):
            chan = rdata[server, 'channel'][z].replace('#', '')
            rdata[server, chan] = {}
            # ##########################################################################################################
            # config file loading/creation for each server_channel instance! DO NOT CHANGE
            rdata[server, chan]['config_file'] = 'duckhunt_' + server + '_' + chan + '.cnf'
            mprint(f"Checking for configuration file: {rdata[server, chan]['config_file']}...")
            if pc.isfile(rdata[server, chan]['config_file']) is False:
                mprint(f"Configuration file {rdata[server, chan]['config_file']} not found, creating default configuration file...")
                config_build(server, '#' + chan)
                mprint(f"Configuration file creation complete for {rdata[server, chan]['config_file']}...")
            else:
                mprint(f"Configuration file {rdata[server, chan]['config_file']} found...")
            mprint(f"Loading configuration from file {rdata[server, chan]['config_file']}...")
            # ##########################################################################################################
            rdata[server, chan]['rules'] = pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'rules')
            rdata[server, chan]['maxducks'] = int(pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'maxducks'))
            rdata[server, chan]['spawntime'] = int(pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'spawntime'))
            rdata[server, chan]['flytime'] = int(pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'flytime'))
            rdata[server, chan]['duckexp'] = int(pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'duckexp'))
            rdata[server, chan]['duckfear'] = int(pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'duckfear'))
            rdata[server, chan]['duckgold'] = int(pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'duckgold'))
            rdata[server, chan]['friendrate'] = int(pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'friendrate'))
            rdata[server, chan]['relays'] = pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'relays').lower()
            rdata[server, chan]['rules'] = pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'rules').lower()
            # rdata[server, chan]['top_shot'] = pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'top_shot').lower()
            rdata[server, chan]['gun_grease'] = pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'gun_grease')
            rdata[server, chan]['silencer'] = pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'silencer')
            rdata[server, chan]['lucky_charm'] = pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'lucky_charm')
            rdata[server, chan]['sunglasses'] = pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'sunglasses')
            rdata[server, chan]['trigger_lock'] = pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'trigger_lock')
            rdata[server, chan]['bread_lock'] = pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'bread_lock')
            rdata[server, chan]['accident_insurance'] = pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'accident_insurance')
            rdata[server, chan]['rain_coat'] = pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'rain_coat')
            rdata[server, chan]['duck_bomb'] = pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'duck_bomb')
            rdata[server, chan]['bombed'] = pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'bombed')
            rdata[server, chan]['bedazzled'] = pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'bedazzled')
            rdata[server, chan]['soggy'] = pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'soggy')
            rdata[server, chan]['expl_ammo'] = pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'expl_ammo')
            rdata[server, chan]['popcorn'] = pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'popcorn')
            rdata[server, chan]['sabotage'] = pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'sabotage')
            rdata[server, chan]['duck_jam'] = pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'duck_jam')
            rdata[server, chan]['confiscated'] = pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'confiscated')
            rdata[server, chan]['disarmed'] = pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'disarmed')
            rdata[server, chan]['jammed'] = pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'jammed')
            rdata[server, chan]['camping_permit'] = pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'camping_permit')
            rdata[server, chan]['camp_count'] = pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'camp_count')
            rdata[server, chan]['illegal_camping'] = pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'illegal_camping')
            rdata[server, chan]['fatigue'] = pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'fatigue')
            # time and date keeping
            rdata[server, chan]['hour'] = pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'hour')
            rdata[server, chan]['day'] = pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'day')
            rdata[server, chan]['week'] = pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'week')
            rdata[server, chan]['month'] = pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'month')
            rdata[server, chan]['year'] = pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'year')
            # top shot statistics
            rdata[server, chan]['top_stat'] = {}
            t_shot = pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'topstat')
            rdata[server, chan]['top_stat']['daily'] = pc.gettok(t_shot, 0, ',')
            rdata[server, chan]['top_stat']['weekly'] = pc.gettok(t_shot, 1, ',')
            rdata[server, chan]['top_stat']['monthly'] = pc.gettok(t_shot, 2, ',')
            rdata[server, chan]['top_stat']['totalstat'] = pc.gettok(t_shot, 3, ',')
            # user data map
            rdata[server, chan]['users'] = {}
            if pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan + '_ducks', 'cache') != '0':
                parser = RawConfigParser()
                parser.optionxform = str
                parser.read(rdata[server, chan]['config_file'])
                tdat = ''
                for name, value in parser.items(server + '_' + chan + '_ducks'):
                    datkey = '%s' % name
                    if datkey == 'cache':
                        continue
                    rdata[server, chan]['users'][datkey] = pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan + '_ducks', datkey)
                    # mprint(f'DATA {datkey}: {rdata[server, chan]['users'][datkey]}')
                    continue
            # flood protection values
            rdata[server, chan]['flood_check'] = pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan, 'floodcheck')
            mprint(f"Configuration from {rdata[server, chan]['config_file']} loaded successfully...")
            mprint(f'Finalizing configuration values for {server} #{chan}...')
            # ###########################################################################
            rdata[server, chan]['duckhunt'] = True  # Auto Start DuckHunt True or False #
            # ###########################################################################
            rdata[server, chan]['game'] = False  # Do not change
            rdata[server, chan]['kick'] = False  # Do not change
            rdata[server, chan]['timer'] = '0'
            rdata[server, chan]['thread'] = ''
            rdata[server, chan]['duck'] = {}
            rdata[server, chan]['golduckxp'] = {}  # For determining golden duck variable xp
            rdata[server, chan]['fatigue_point'] = 0  # Always leave at 0
            rdata[server, chan]['fear_factor'] = False  # do not change
            rdata[server, chan]['flood'] = 0
            rdata[server, chan]['flood_time'] = pc.cputime()
            rdata[server, chan]['flood_cont'] = False
            rdata[server, chan]['flood_timer'] = ''

            for y in range(rdata[server, chan]['maxducks']):
                rdata[server, chan]['duck'][y] = '0'  # Duck ID assignment (leave at '0')
                rdata[server, chan]['golduckxp'][y] = '0'
                continue
            mprint(f'Loasding configuration for {server} #{chan} completed successfuly.')
            continue
        continue

    mprint(f"{rdata['ptitle']} * Version: {rdata['pversion']} By: {rdata['pauthor']} - Module loaded successfully.")

# ======================================================================================================================
# KICK Event (for timer correspondance)
# evt_kick('servername', b':Neo_Nemesis!~TheOne@th3.m4tr1x.h4ck3d.y0u KICK #testduck zcore :testing 1 2 3')
async def evt_kick(server, kickdata):
    global rdata

    kdata = kickdata.split(b' ')

    # Ignore anything not listed in duckhunt.cnf server/channel info.
    if pc.iistok(rdata['serverlist'], server, ',') is False:
        return
    if pc.iistok(rdata[server, 'channels'], str(kdata[2].decode()).lower(), ',') is False:
        return

    dchannel = kdata[2].decode()
    dchannel = dchannel.lower()
    chan = dchannel.replace('#', '')

    # This lets the script know that the bot has been kicked (see the JOIN event below)
    # zcore is programmed to rejoin a channel after being kicked
    # This value prevents duckhunt from 'auto starting' when rejoining the channel
    rdata[server, chan]['kick'] = True
    return

# ======================================================================================================================
# JOIN Event (for self)
# evt_join('servername', b':Username!~Host@mask.net JOIN :#Channel')
async def evt_join(server, joindata):
    global rdata

    jdata = joindata.split(b' ')

    # Ignore anything not listed in duckhunt.cnf server/channel info.
    if pc.iistok(rdata['serverlist'], server, ',') is False:
        return
    jdata2 = jdata[2].decode()
    jdata2 = jdata2.lower()
    jdata2 = jdata2.replace(':', '')
    if pc.iistok(rdata[server, 'channels'], jdata2, ',') is False:
        return

    username = pc.gettok(jdata[0], 0, b'!')
    username = username.replace(b':', b'')
    dusername = username.decode()
    channel = jdata[2].replace(b':', b'')
    dchannel = channel.decode()
    dchannel = dchannel.lower()
    chan = dchannel.replace('#', '')

    # If it is not self joining, ignore
    if dusername.lower() != rdata[server, 'botname'].lower():
        return
    else:
        # If the bot was kicked, and is rejoining the channel (from KICK event)
        if rdata[server, chan]['kick'] is True:
            rdata[server, chan]['kick'] = False
            return
        # Auto start on join
        if rdata[server, chan]['duckhunt'] is True:
            await duckhunt(server, dchannel, 'start')
#  =====================================================================================================================
# PRIVMSG Event
# evt_privmsg('servername', b':Username!~Host@mask.net PRIVMSG target :Message data')
async def evt_privmsg(server, message):
    global rdata

    mdata = message.split(b' ')
    # Ignore abything not listed in duckhunt.cnf server/channel info.
    if pc.iistok(rdata['serverlist'], server, ',') is False:
        return
    if b'#' in mdata[2] and pc.iistok(rdata[server, 'channels'], str(mdata[2].decode()).lower(), ',') is False:
        return		
    username = pc.gettok(mdata[0], 0, b'!')
    username = username.replace(b':', b'')
    dusername = username.decode()
    channel = mdata[2]
    dchannel = channel.decode()
    dchannel = dchannel.lower()
    chan = dchannel.replace('#', '')
    sect = server + '_' + chan
    dsect = server + '_' + chan + '_ducks'

    # admin/botmaster controls
    if b'#' in channel and pc.is_admin(server, dusername) is True:
        if mdata[3].lower() == b':!duckhunt' and len(mdata) > 4:
            if mdata[4].lower() == b'on':
                if rdata[server, chan]['duckhunt'] is True:
                    pc.privmsg_(server, channel, 'Super DuckHunt is already turned on')
                    return
                else:
                    rdata[server, chan]['duckhunt'] = True
                    # pc.privmsg_(server, channel, 'Super DuckHunt has been turned on')
                    await duckhunt(server, dchannel, 'start')
                    return
            elif mdata[4].lower() == b'off':
                if rdata[server, chan]['duckhunt'] is False:
                    pc.privmsg_(server, channel, 'Super DuckHunt is already turned off.')
                    return
                else:
                    rdata[server, chan]['duckhunt'] = False
                    # pc.privmsg_(server, channel, 'Super DuckHunt has been turned off.')
                    await duckhunt(server, dchannel, 'stop')
                    return

    # put this here so you can use admin controls at any time
    if b'#' in channel and rdata[server, chan]['game'] is False:
        return

    # ==================================================================================================================
    # CHANNEL User Commands !<commands>
    # ==================================================================================================================
    if b'#' in channel:

        # FLOOD CONTROLS =*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=

        # flood control is active, ignore commands ---------------------------------------------------------------------
        if rdata[server, chan]['flood_check'] == 'on':
            # flood control activated
            if rdata[server, chan]['flood_cont'] is True:
                if mdata[3].lower() == b':!flood':
                    if pc.is_admin(server, dusername) is True or pc.is_botmaster(dusername) is True:
                        rdata[server, chan]['flood_time'] = pc.cputime()
                        rdata[server, chan]['flood'] = 0
                        rdata[server, chan]['flood_cont'] = False
                        pc.privmsg_(server, channel, '\x037* Flood Control Override by ' + username.decode() + ' *\x03')
                        return
                else:
                    return
            # flood control not activated - determine if activation needed
            else:
                # rdata[server, chan]['flood'] = int(rdata[server, chan]['flood']) + 1
                f_time = pc.cputime() - float(rdata[server, chan]['flood_time'])
                # threshold not reached, reset time and count
                if round(f_time) > 20 and int(rdata[server, chan]['flood']) < 16:
                    rdata[server, chan]['flood_time'] = pc.cputime()
                    rdata[server, chan]['flood'] = 0
                # command threshold reached, check time
                if int(rdata[server, chan]['flood']) > 16:
                    f_time = pc.cputime() - float(rdata[server, chan]['flood_time'])
                    # threshold reached for time and commands, activate flood control
                    if round(f_time) <= 20:
                        rdata[server, chan]['flood_cont'] = True
                        rdata[server, chan]['flood_timer'] = pc.cputime()
                        pc.privmsg_(server, channel, '\x034* Flood Control Activated *\x03')
                        return
                    # threshhold not reached, reset time and count
                    if round(f_time) > 10:
                        rdata[server, chan]['flood_time'] = pc.cputime()
                        rdata[server, chan]['flood'] = 0

        # =*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*
        # --------------------------------------------------------------------------------------------------------------
        # !topduck
        if mdata[3].lower() == b':!topduck':
            # print(f'Top duck!')
            # pc.privmsg_(server, channel, 'async TopDuck!')

            # increase flood time
            rdata[server, chan]['flood'] = int(rdata[server, chan]['flood']) + 1
            # command
            topduck(server, channel)
            return

        # --------------------------------------------------------------------------------------------------------------
        # !duckstats
        if mdata[3].lower() == b':!duckstats':
            # increase flood time
            rdata[server, chan]['flood'] = int(rdata[server, chan]['flood']) + 5
            
            # command
            if len(mdata) >= 4:
                if len(mdata) == 4:
                    if is_player(server, channel, username) is False:
                        pc.privmsg_(server, channel, 'User ' + username.decode() + " has not played yet.")
                        return
                    duckstats(server, channel, username, username)
                    return
                if len(mdata) == 5:
                    dsuser = mdata[4].decode()
                    # checks and corrects case sensativity if specified user is in the channel
                    if pc.is_on_chan(server, channel, mdata[4]) is True:
                        dsuser = pc.ul_case(server, channel, mdata[4].decode())
                    if is_player(server, channel, mdata[4]) is False:
                        pc.privmsg_(server, channel, 'User ' + dsuser + " has not played yet.")
                        return
                    # checks and corrects case sensativity if specified user is not in the channel
                    dsuser = player_case(server, channel, mdata[4])
                    duckstats(server, channel, username, dsuser.encode())
                    return
            return
        # --------------------------------------------------------------------------------------------------------------
        # Shop
        if mdata[3].lower() == b':!shop':
            # increase flood count by 1
            rdata[server, chan]['flood'] = int(rdata[server, chan]['flood']) + 1
            
            # haven't played yet
            if pc.cnfexists(rdata[server, chan]['config_file'], dsect, dusername) is False:
                pc.notice_(server, username, username.decode() + " you can't use the shop yet because you haven't played. Shoot some ducks first.")
                return
            # !shop - shop menu
            if len(mdata) == 4:
                # increase flood count by addition 3 for shop menu
                rdata[server, chan]['flood'] = int(rdata[server, chan]['flood']) + 3
                # activate shop menu
                shopmenu(server, channel, username)
                return
            if len(mdata) >= 5:
                shopid = mdata[4].decode()
                if shopid.isnumeric() is False or isinstance(str(shopid), float) is True:
                    pc.notice_(server, username, 'Invalid shop request!')
                    return
                if int(shopid) > 26 or int(shopid) <= 0:
                    pc.notice_(server, username, 'Invalid item ID!')
                    return
                # print(f'async Shop Item {shopid}')
                # pc.privmsg_(server, channel, 'async Shop Item ' + str(shopid))
                if len(mdata) >= 6:
                    shop(server, channel, username, int(shopid), mdata[5])
                else:
                    shop(server, channel, username, int(shopid))
                return
            return

        # --------------------------------------------------------------------------------------------------------------
        # !bang
        if mdata[3].lower() == b':!bang':
            if game_rules(server, dchannel, 'bang') == 'off':
                return

            # increase flood time
            rdata[server, chan]['flood'] = int(rdata[server, chan]['flood']) + 1
            # pc.privmsg_(server, channel, 'Bang!')
            bang(server, channel, username)
            return

        # --------------------------------------------------------------------------------------------------------------
        # !reload
        if mdata[3].lower() == b':!reload':
            if game_rules(server, dchannel, 'bang') == 'off':
                return

            # increase flood time
            rdata[server, chan]['flood'] = int(rdata[server, chan]['flood']) + 1
            # pc.privmsg_(server, channel, 'Reload!')
            reload(server, channel, username)
            return

        # --------------------------------------------------------------------------------------------------------------
        # !bef
        if mdata[3].lower() == b':!bef':
            if game_rules(server, dchannel, 'bef') == 'off':
                return

            # increase flood time
            rdata[server, chan]['flood'] = int(rdata[server, chan]['flood']) + 1
            # pc.privmsg_(server, channel, 'Bef!')
            bef(server, channel, username)
            return

        # --------------------------------------------------------------------------------------------------------------
        # !bread
        if mdata[3].lower() == b':!bread' or mdata[3].lower() == b':!reloaf':
            if game_rules(server, dchannel, 'bef') == 'off':
                return

            # increase flood time
            rdata[server, chan]['flood'] = int(rdata[server, chan]['flood']) + 1
            # pc.privmsg_(server, channel, 'Reloaf!')
            reloaf(server, channel, username)
            return

        # --------------------------------------------------------------------------------------------------------------
        # !lastduck
        if mdata[3].lower() == b':!lastduck':
            # increase flood time
            rdata[server, chan]['flood'] = int(rdata[server, chan]['flood']) + 1
            # pc.privmsg_(server, channel, 'LastDuck!')
            last_duck(server, dchannel, dusername)
            return

        # --------------------------------------------------------------------------------------------------------------
        # !release - removes a users illegal camping penalty
        # ###### needs its own function? ###### #
        if mdata[3].lower() == b':!release' and pc.is_admin(server, dusername) is True:
            # increase flood time
            rdata[server, chan]['flood'] = int(rdata[server, chan]['flood']) + 1

            # self release (!release) ----------------------------------------------------------------------------------
            if len(mdata) == 4:
                if pc.istok_n(rdata[server, chan]['illegal_camping'], dusername, ',', '^', 0) is False:
                    pc.privmsg_(server, channel, username.decode() + ' > You do not have an illegal camping penalty.')
                    return
                time_data(server, channel, dusername, 'illegal_camping', 'rem')
                pc.privmsg_(server, channel, username.decode() + "'s illegal camping penalty has been lifted. Buy a camping permit next time! \x034[By order of: " + dusername + ']\x03')
                return
        # !release username and !release all ---------------------------------------------------------------------------
            if len(mdata) == 5:
                if mdata[4] == b'all':
                    time_data(server, dchannel, '0', 'illegal_camping', 'clear', '0')
                    pc.privmsg_(server, channel, '\x01ACTION releases all hunters illegal camping penalties. Buy a camping permit next time! \x034[By order of: ' + username.decode() + ']\x03')
                    return
                if pc.is_on_chan(server, channel, mdata[4]) is False:
                    pc.privmsg_(server, channel, mdata[4].decode() + ' is not in the channel.')
                    return
                duser = pc.ul_case(server, channel, mdata[4].decode())
                if pc.istok_n(rdata[server, chan]['illegal_camping'], duser, ',', '^', '0') is False:
                    pc.privmsg_(server, channel, duser + ' does not have an illegal camping penalty.')
                    return
                time_data(server, channel, duser, 'illegal_camping', 'rem')
                pc.privmsg_(server, channel, duser + "'s illegal camping penalty has been lifted. Buy a camping permit next time! \x034[By order of: " + dusername + ']\x03')
                return

        # --------------------------------------------------------------------------------------------------------------
        # !rearm
        # ###### needs its own function? ###### #
        if mdata[3].lower() == b':!rearm' and pc.is_admin(server, dusername) is True:
            # increase flood time
            rdata[server, chan]['flood'] = int(rdata[server, chan]['flood']) + 1

            # rules disabled
            if game_rules(server, dchannel, 'bang') == 'off':
                return
            # !rearm (self rearm) --------------------------------------------------------------------------------------
            if len(mdata) == 4:
                if pc.iistok(rdata[server, chan]['confiscated'], dusername, ',') is False:
                    pc.privmsg_(server, channel, username.decode() + ' > Your gun is not confiscated.')
                    return
                ctrl_data(server, dchannel, dusername, 'confiscated', 'rem')
                pc.privmsg_(server, channel, '\x01ACTION returns ' + username.decode() + "'s gun.\x01")
                return
            # !rearm username and !rearm all ---------------------------------------------------------------------------
            if len(mdata) == 5:
                if mdata[4] == b'all':
                    ctrl_data(server, dchannel, dusername, 'confiscated', 'clear')
                    pc.privmsg_(server, channel, '\x01ACTION returns all confiscated guns to the hunters.\x01')
                    return
                # duser = mdata[4].decode()
                # duser = duser.lower()
                if pc.is_on_chan(server, channel, mdata[4]) is False:
                    pc.privmsg_(server, channel, mdata[4].decode() + ' is not in the channel.')
                    return
                duser = pc.ul_case(server, channel, mdata[4].decode())
                if pc.iistok(rdata[server, chan]['confiscated'], duser, ',') is False:
                    pc.privmsg_(server, channel, duser + "'s gun is not confiscated.")
                    return
                if pc.iistok(rdata[server, chan]['confiscated'], duser, ',') is True:
                    ctrl_data(server, dchannel, duser, 'confiscated', 'rem')
                    pc.privmsg_(server, channel, '\x01ACTION returns ' + duser + "'s gun.\x01")
                    return
            # print(f'Rearm!')
            # pc.privmsg_(server, channel, 'Rearm!')
            return

        # --------------------------------------------------------------------------------------------------------------
        # !disarm
        # ###### needs its own function ###### #
        if mdata[3].lower() == b':!disarm' and pc.is_admin(server, dusername) is True:
            # increase flood time
            rdata[server, chan]['flood'] = int(rdata[server, chan]['flood']) + 1
            # rules disabled
            if game_rules(server, dchannel, 'bang') == 'off':
                return
            if len(mdata) == 5:
                if pc.is_on_chan(server, channel, mdata[4]) is False:
                    pc.privmsg_(server, channel, mdata[4].decode() + ' is not in the channel.')
                    return
                duser = pc.ul_case(server, channel, mdata[4].decode())
                if duser == dusername:
                    pc.notice_(server, username, "Don't do that to yourself!")
                    return
                if duser.lower() == rdata[server, 'botname'].lower():
                    pc.notice_(server, username, 'Nice try ;-)')
                    return
                if pc.iistok(rdata[server, chan]['confiscated'], duser, ',') is True:
                    pc.privmsg_(server, channel, duser + "'s gun is already confiscated.")
                    return
                ctrl_data(server, dchannel, duser, 'confiscated', 'add')
                pc.privmsg_(server, channel, '\x01ACTION > frisks ' + duser + ' and confiscates the gun.     \x034[GUN CONFISCATED: By order of ' + username.decode() + ']\x03')
            # print(f'Disarm!')
            # pc.privmsg_(server, channel, 'Disarm!')
            return

        # --------------------------------------------------------------------------------------------------------------
        # !bomb
        if mdata[3].lower() == b':!bomb':
            if len(mdata) == 5:
                # increase flood time
                rdata[server, chan]['flood'] = int(rdata[server, chan]['flood']) + 1
                # set target player
                targ = mdata[4].decode()
                # print(f'Bomb!')
                # pc.privmsg_(server, channel, 'Bomb!')
                duck_bomb(server, dchannel, dusername, targ)
            return

        # --------------------------------------------------------------------------------------------------------------
        # !swim
        if mdata[3].lower() == b':!swim':
            # increase flood time
            rdata[server, chan]['flood'] = int(rdata[server, chan]['flood']) + 1
            # print(f'Swim!')
            if pc.cnfexists(rdata[server, chan]['config_file'], dsect, dusername) is False:
                pc.privmsg_(server, channel, "You haven't played yet. Shoot some ducks first.")
                return
            # pc.privmsg_(server, channel, 'Swim!')
            swim(server, channel, username)
            return

        # --------------------------------------------------------------------------------------------------------------
        # !rules
        if mdata[3].lower() == b':!rules':
            # increase flood time
            rdata[server, chan]['flood'] = int(rdata[server, chan]['flood']) + 3
            # send rules message
            game_rules(server, dchannel, 'msg', dusername)
            return

        # Channel statistics commands ----------------------------------------------------------------------------------
        # !tshot
        if mdata[3].lower() == b':!tshot' or mdata[3].lower() == b':!totals':
            # increase flood time
            rdata[server, chan]['flood'] = int(rdata[server, chan]['flood']) + 1
            tstat(server, channel, 'total')
            return

        # --------------------------------------------------------------------------------------------------------------
        # !daily
        if mdata[3].lower() == b':!daily' or mdata[3].lower() == b':!dshot':
            # increase flood time
            rdata[server, chan]['flood'] = int(rdata[server, chan]['flood']) + 1
            tstat(server, channel, 'daily')
            return

        # --------------------------------------------------------------------------------------------------------------
        # !weekly
        if mdata[3].lower() == b':!weekly' or mdata[3].lower() == b':!wshot':
            # increase flood time
            rdata[server, chan]['flood'] = int(rdata[server, chan]['flood']) + 1
            tstat(server, channel, 'weekly')
            return

        # --------------------------------------------------------------------------------------------------------------
        # !monthly
        if mdata[3].lower() == b':!monthly' or mdata[3].lower() == b':!mshot':
            # increase flood time
            rdata[server, chan]['flood'] = int(rdata[server, chan]['flood']) + 1
            tstat(server, channel, 'monthly')
            return

        # --------------------------------------------------------------------------------------------------------------
        # !help
        if mdata[3].lower() == b':!help':
            # increase flood time
            rdata[server, chan]['flood'] = int(rdata[server, chan]['flood']) + 1
            pc.privmsg_(server, channel, 'For DuckHunt HELP: https://m0de-60.github.io/super-duckhunt-web/super-duckhunt-help.htm')
            return

        # --------------------------------------------------------------------------------------------------------------
        # !about
        if mdata[3].lower() == b':!about':
            # increase flood time
            rdata[server, chan]['flood'] = int(rdata[server, chan]['flood']) + 1
            pc.privmsg_(server, channel, '[ABOUT: ' + rdata['ptitle'] + ' ' + rdata['pversion'] + ' zCore Plugin Module] [AUTHOR: ' + rdata['pauthor'] + '] [WEBSITE: ' + rdata['pweb'] + ' ]')
            return

        return

    # ==================================================================================================================
    # PRIVMSG Commands /msg duckhunt <commands>
    # ==================================================================================================================
    if b'#' not in channel:
        # --------------------------------------------------------------------------------------------------------------
        # BotMaster and Admin Commands
        # --------------------------------------------------------------------------------------------------------------
        # /msg duckhunt spawn #channel <type> (BOTMASTER & ADMIN)
        if mdata[3].lower() == b':spawn' and pc.is_admin(server, dusername) is True:
            # invalid syntax -------------------------------------------------------------------------------------------
            if len(mdata) == 4:
                pc.notice_(server, username, '[DuckHunt] * Invalid syntax.')
                return
            # invalid channel name -------------------------------------------------------------------------------------
            if len(mdata) >= 5:
                if b'#' not in mdata[4] and len(mdata) == 5:
                    pc.notice_(server, username, '[DuckHunt] * Invalid channel name.')
                    return
                # channel is not a duckhunt channel --------------------------------------------------------------------
                if pc.iistok(rdata[server, 'channels'], str(mdata[4].decode()).lower(), ',') is False:
                    pc.notice_(server, username, '[DuckHunt] * Channel name is not a listed DuckHunt channel.')
                    return
                # changes these values to the input data
                dchannel = mdata[4].decode()
                dchannel = dchannel.lower()
                chan = dchannel.replace('#', '')
                # maximum ducks are already spawned in channel ---------------------------------------------------------
                if ducksdata(server, dchannel) >= rdata[server, chan]['maxducks']:
                    pc.notice_(server, username, '[DuckHunt] * The maximum amount of ducks exist.')
                # /msg duckhunt spawn #channel - spawn random duck in channel ------------------------------------------
                if len(mdata) == 5:
                    await spawnduck(server, dchannel)
                    return
                # /msg duckhunt spawn #channel <normal/golden> - spawn a normal or golden duck in channel --------------
                elif len(mdata) == 6:
                    # /msg duckhunt spawn #channel normal --------------------------------------------------------------
                    if mdata[5] == b'normal':
                        await spawnduck(server, dchannel, 'normal')
                        return
                    # /msg duckhunt spawn #chnnael golden --------------------------------------------------------------
                    elif mdata[5] == b'gold' or mdata[5] == b'golden':
                        await spawnduck(server, dchannel, 'gold')
                        return
                    # invalid duck type --------------------------------------------------------------------------------
                    else:
                        pc.notice_(server, username, '[DuckHunt] * Invalid duck type.')
                        return
                else:
                    return 0
        # --------------------------------------------------------------------------------------------------------------
        # /msg duckhunt view <channel> <data>
        # allows admins/botmasters to view timed data (TO FINISH FOR v2.0.0 RELEASE)
        # <data> can be:
        # # # # # # # # # 'soggy', 'bombed', 'trigger_lock', 'bread_lock', 'camp_count', 'expl_ammo', 'illegal_camping'
        # # # # # # # # # 'bedazzled', 'sabotage', 'gun_grease', 'sunglasses', 'silencer', 'lucky_charm', 'accident_insurance'
        # # # # # # # # # 'rain_coat', 'duck_bomb', 'confiscated', 'disarmed', 'popcorn', 'camping_permit', 'fatigue'
        # this will send a NOTICE message to the admin/botmaster detailing all users and data in the specified lists.
        # if mdata[3].lower() == b':view' and pc.is_admin(server, dusername) is True:
        #    if len(mdata) < 6:
        #        pc.notice_(server, username, '[DuckHunt] * Invalid input. Use: /msg ' + rdata[server, 'botname'] + ' view #channel <data>')
        #        return
        #    if b'#' not in mdata[4]:
        #        pc.notice_(server, username, '[DuckHunt] * Invalid request. Channel name must contain a hash "#channel"')
        #        return
        #    chan = mdata[4].lower()
        #    chan = chan.decode()
        #    if pc.istok(rdata[server, 'channels'], chan, ',') is False:
        #        pc.notice_(server, username, '[DuckHunt] * Invalid input. Channel ' + mdata[4].decode() + ' is not a DuckHunt channel on this server instance.')
        #        return
        #    dat = mdata[5].decode()
        #    dat = dat.lower()
        #    if pc.cnfexists(rdata[server, chan]['config_file'], server + '_' + chan, dat) is False:
        #        pc.notice_(server, username, '[DuckHunt] * Invalid request. Data ' + mdata[5].decode() + " doesn't exist.")
        #        return
        #    # determine data type
        #
        #    # build data message
        #
        #    # send data message
        # --------------------------------------------------------------------------------------------------------------
        # /msg duckhunt maxducks <channel> <X>
        # sets the maxducks value (numbers only!)
        if mdata[3].lower() == b':maxducks' and pc.is_botmaster(dusername) is True:
            if len(mdata) < 6:
                pc.notice_(server, username, '[DuckHunt] * Invalid input. Use: /msg ' + rdata[server, 'botname'] + ' maxducks #channel <x>')
                return
            if b'#' not in mdata[4]:
                pc.notice_(server, username, '[DuckHunt] * Invalid request. Channel name must contain a hash "#channel"')
                return
            chan = mdata[4].decode()
            chan = chan.lower()
            if pc.istok(rdata[server, 'channels'], chan, ',') is False:
                pc.notice_(server, username, '[DuckHunt] * Invalid input. Channel ' + mdata[4].decode() + ' is not a DuckHunt channel on this server instance.')
                return
            val = mdata[5].decode()
            if mdata[5].lower() == b'view':
                pc.notice_(server, username, '[DuckHunt] * The current maxducks value for ' + mdata[4].decode() + ' is: ' + str(rdata[server, chan.replace('#', '')]['maxducks']) + ' ducks.')
                return
            if val.isnumeric() is False or isinstance(str(val), float) is True:
                pc.notice_(server, username, '[DuckHunt] * Invalid request. Value must be an integer.')
                return
            chan = chan.replace('#', '')
            rdata[server, chan]['maxducks'] = int(val)
            pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'maxducks', str(val))
            pc.notice_(server, username, '[DuckHunt] * maxducks value changed to: ' + str(val) + ' ducks.')
            return

        # --------------------------------------------------------------------------------------------------------------
        # /msg duckhunt spawntime <channel> <X>
        # sets the spawntime value (numbers only!)
        if mdata[3].lower() == b':spawntime' and pc.is_botmaster(dusername) is True:
            if len(mdata) < 6:
                pc.notice_(server, username, '[DuckHunt] * Invalid input. Use: /msg ' + rdata[server, 'botname'] + ' spawntime #channel <x>')
                return
            if b'#' not in mdata[4]:
                pc.notice_(server, username, '[DuckHunt] * Invalid request. Channel name must contain a hash "#channel"')
                return
            chan = mdata[4].decode()
            chan = chan.lower()
            if pc.istok(rdata[server, 'channels'], chan, ',') is False:
                pc.notice_(server, username, '[DuckHunt] * Invalid input. Channel ' + mdata[4].decode() + ' is not a DuckHunt channel on this server instance.')
                return
            val = mdata[5].decode()
            if mdata[5].lower() == b'view':
                pc.notice_(server, username, '[DuckHunt] * The current spawntime value for ' + mdata[4].decode() + ' is: ' + str(rdata[server, chan.replace('#', '')]['spawntime']) + ' seconds.')
                return
            if val.isnumeric() is False or isinstance(str(val), float) is True:
                pc.notice_(server, username, '[DuckHunt] * Invalid request. Value must be an integer.')
                return
            chan = chan.replace('#', '')
            rdata[server, chan]['spawntime'] = int(val)
            pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'spawntime', str(val))
            pc.notice_(server, username, '[DuckHunt] * spawntime value changed to: ' + str(val) + ' seconds.')
            return

        # --------------------------------------------------------------------------------------------------------------
        # /msg duckhunt flytime <channel> <X>
        # sets the flytime value (numbers only!)
        if mdata[3].lower() == b':flytime' and pc.is_botmaster(dusername) is True:
            if len(mdata) < 6:
                pc.notice_(server, username, '[DuckHunt] * Invalid input. Use: /msg ' + rdata[server, 'botname'] + ' flytime #channel <x>')
                return
            if b'#' not in mdata[4]:
                pc.notice_(server, username, '[DuckHunt] * Invalid request. Channel name must contain a hash "#channel"')
                return
            chan = mdata[4].decode()
            chan = chan.lower()
            if pc.istok(rdata[server, 'channels'], chan, ',') is False:
                pc.notice_(server, username, '[DuckHunt] * Invalid input. Channel ' + mdata[4].decode() + ' is not a DuckHunt channel on this server instance.')
                return
            val = mdata[5].decode()
            if mdata[5].lower() == b'view':
                pc.notice_(server, username, '[DuckHunt] * The current flytime value for ' + mdata[4].decode() + ' is: ' + str(rdata[server, chan.replace('#', '')]['flytime']) + ' seconds.')
                return
            if val.isnumeric() is False or isinstance(str(val), float) is True:
                pc.notice_(server, username, '[DuckHunt] * Invalid request. Value must be an integer.')
                return
            chan = chan.replace('#', '')
            rdata[server, chan]['flytime'] = int(val)
            pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'flytime', str(val))
            pc.notice_(server, username, '[DuckHunt] * flytime value changed to: ' + str(val) + ' seconds.')
            return

        # --------------------------------------------------------------------------------------------------------------
        # /msg duckhunt duckexp <channel> <x>
        # sets the duckexp value (numbers only!)
        if mdata[3].lower() == b':duckexp' and pc.is_botmaster(dusername) is True:
            if len(mdata) < 6:
                pc.notice_(server, username, '[DuckHunt] * Invalid input. Use: /msg ' + rdata[server, 'botname'] + ' duckexp #channel <x>')
                return
            if b'#' not in mdata[4]:
                pc.notice_(server, username, '[DuckHunt] * Invalid request. Channel name must contain a hash "#channel"')
                return
            chan = mdata[4].decode()
            chan = chan.lower()
            if pc.istok(rdata[server, 'channels'], chan, ',') is False:
                pc.notice_(server, username, '[DuckHunt] * Invalid input. Channel ' + mdata[4].decode() + ' is not a DuckHunt channel on this server instance.')
                return
            val = mdata[5].decode()
            if mdata[5].lower() == b'view':
                pc.notice_(server, username, '[DuckHunt] * The current duckexp value for ' + mdata[4].decode() + ' is: ' + str(rdata[server, chan.replace('#', '')]['duckexp'] + ' xp.'))
                return
            if val.isnumeric() is False or isinstance(str(val), float) is True:
                pc.notice_(server, username, '[DuckHunt] * Invalid request. Value must be an integer.')
                return
            chan = chan.replace('#', '')
            rdata[server, chan]['duckexp'] = int(val)
            pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'duckexp', str(val))
            pc.notice_(server, username, '[DuckHunt] * duckexp value changed to: ' + str(val) + ' xp.')
            return

        # --------------------------------------------------------------------------------------------------------------
        # /msg duckhunt duckfear <channel> <x>
        # sets the duckfear value (numbers only!)
        if mdata[3].lower() == b':duckfear' and pc.is_botmaster(dusername) is True:
            if len(mdata) < 6:
                pc.notice_(server, username, '[DuckHunt] * Invalid input. Use: /msg ' + rdata[server, 'botname'] + ' duckfear #channel <x>')
                return
            if b'#' not in mdata[4]:
                pc.notice_(server, username, '[DuckHunt] * Invalid request. Channel name must contain a hash "#channel"')
                return
            chan = mdata[4].decode()
            chan = chan.lower()
            if pc.istok(rdata[server, 'channels'], chan, ',') is False:
                pc.notice_(server, username, '[DuckHunt] * Invalid input. Channel ' + mdata[4].decode() + ' is not a DuckHunt channel on this server instance.')
                return
            val = mdata[5].decode()
            if mdata[5].lower() == b'view':
                pc.notice_(server, username, '[DuckHunt] * The current duckfear value for ' + mdata[4].decode() + ' is: ' + str(rdata[server, chan.replace('#', '')]['duckfear']) + ' fear points.')
                return
            if val.isnumeric() is False or isinstance(str(val), float) is True:
                pc.notice_(server, username, '[DuckHunt] * Invalid request. Value must be an integer.')
                return
            chan = chan.replace('#', '')
            rdata[server, chan]['duckfear'] = int(val)
            pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'duckfear', str(val))
            pc.notice_(server, username, '[DuckHunt] * duckfear value changed to: ' + str(val) + ' fear points.')
            return

        # --------------------------------------------------------------------------------------------------------------
        # /msg duckhunt duckgold <channel> <x>
        # sets the duckgold value (numbers only!)
        if mdata[3].lower() == b':duckgold' and pc.is_botmaster(dusername) is True:
            if len(mdata) < 6:
                pc.notice_(server, username, '[DuckHunt] * Invalid input. Use: /msg ' + rdata[server, 'botname'] + ' duckgold #channel <x>')
                return
            if b'#' not in mdata[4]:
                pc.notice_(server, username, '[DuckHunt] * Invalid request. Channel name must contain a hash "#channel"')
                return
            chan = mdata[4].decode()
            chan = chan.lower()
            if pc.istok(rdata[server, 'channels'], chan, ',') is False:
                pc.notice_(server, username, '[DuckHunt] * Invalid input. Channel ' + mdata[4].decode() + ' is not a DuckHunt channel on this server instance.')
                return
            val = mdata[5].decode()
            if mdata[5].lower() == b'view':
                pc.notice_(server, username, '[DuckHunt] * The current duckgold value for ' + mdata[4].decode() + ' is: ' + str(rdata[server, chan.replace('#', '')]['duckgold']) + '%.')
                return
            if val.isnumeric() is False or isinstance(str(val), float) is True:
                pc.notice_(server, username, '[DuckHunt] * Invalid request. Value must be an integer.')
                return
            chan = chan.replace('#', '')
            rdata[server, chan]['duckgold'] = int(val)
            pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'duckgold', str(val))
            pc.notice_(server, username, '[DuckHunt] * duckgold value changed to: ' + str(val) + '%.')
            return

        # --------------------------------------------------------------------------------------------------------------
        # /msg duckhunt friendrate <channel> <x>
        # sets the friendrate value (numbers only!)
        if mdata[3].lower() == b':friendrate' and pc.is_botmaster(dusername) is True:
            if len(mdata) < 6:
                pc.notice_(server, username, '[DuckHunt] * Invalid input. Use: /msg ' + rdata[server, 'botname'] + ' friendrate #channel <x>')
                return
            if b'#' not in mdata[4]:
                pc.notice_(server, username, '[DuckHunt] * Invalid request. Channel name must contain a hash "#channel"')
                return
            chan = mdata[4].decode()
            chan = chan.lower()
            if pc.istok(rdata[server, 'channels'], chan, ',') is False:
                pc.notice_(server, username, '[DuckHunt] * Invalid input. Channel ' + mdata[4].decode() + ' is not a DuckHunt channel on this server instance.')
                return
            val = mdata[5].decode()
            if mdata[5].lower() == b'view':
                pc.notice_(server, username, '[DuckHunt] * The current friendrate value for ' + mdata[4].decode() + ' is: ' + str(rdata[server, chan.replace('#', '')]['friendrate']) + '%.')
                return
            if val.isnumeric() is False or isinstance(str(val), float) is True:
                pc.notice_(server, username, '[DuckHunt] * Invalid request. Value must be an integer.')
                return
            chan = chan.replace('#', '')
            rdata[server, chan]['friendrate'] = int(val)
            pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'friendrate', str(val))
            pc.notice_(server, username, '[DuckHunt] * friendrate value changed to: ' + str(val) + '%.')
            return

        # --------------------------------------------------------------------------------------------------------------
        # /msg duckhunt floodcheck <channel> <on/off>
        # turns flood contorl on or off (recommended to keep on)
        if mdata[3].lower() == b':floodcheck' and pc.is_botmaster(dusername) is True:
            if len(mdata) <= 5:
                pc.notice_(server, username, '[DuckHunt] * Invalid input. Use: /msg ' + rdata[server, 'botname'] + ' floodcheck #channel <on/off>')
                return
            if b'#' not in mdata[4]:
                pc.notice_(server, username, '[DuckHunt] * Invalid request. Channel name must contain a hash "#channel"')
                return
            chan = mdata[4].decode()
            chan = chan.lower()
            if pc.istok(rdata[server, 'channels'], chan, ',') is False:
                pc.notice_(server, username, '[DuckHunt] * Invalid input. Channel ' + mdata[4].decode() + ' is not a DuckHunt channel on this server instance.')
                return
            chan = chan.replace('#', '')
            if mdata[5] == b'on':
                if rdata[server, chan]['flood_check'] == 'on':
                    pc.notice_(server, username, '[DuckHunt] * Flood control is already turned on.')
                    return
                rdata[server, chan]['flood_check'] = 'on'
                pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'floodcheck', 'on')
                pc.notice_(server, username, '[DuckHunt] * Flood control has been turned ON.')
                return
            elif mdata[5] == b'off':
                if rdata[server, chan]['flood_check'] == 'off':
                    pc.notice_(server, username, '[DuckHunt] * Flood control is already turned off.')
                    return
                rdata[server, chan]['flood_check'] = 'off'
                pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'floodcheck', 'off')
                pc.notice_(server, username, '[DuckHunt] * Flood control has been turned OFF.')
                return
            else:
                pc.notice_(server, username, '[DuckHunt] * Invalid input. Use: /msg ' + rdata[server, 'botname'] + ' floodcheck #channel <on/off>')
                return
        # --------------------------------------------------------------------------------------------------------------
        # /msg duckhunt duckstats #channel player
        if mdata[3].lower() == b':duckstats' and pc.is_admin(server, dusername) is True:
            if len(mdata) == 4:
                pc.notice_(server, username, '[DuckHunt] * Invalid input. Use: /msg ' + rdata[server, 'botname'] + ' duckstats <channel> OR /msg ' + rdata[server, 'botname'] + ' duckstats <channel> <player name>')
                return
            if len(mdata) >= 5:
                if b'#' not in mdata[4]:
                    pc.notice_(server, username, '[DuckHunt] * Invalid request. Channel name must contain a hash "#channel"')
                    return
                chan = mdata[4].decode()
                chan = chan.lower()
                if pc.istok(rdata[server, 'channels'], chan, ',') is False:
                    pc.notice_(server, username, '[DuckHunt] * Invalid input. Channel ' + mdata[4].decode() + ' is not a DuckHunt channel on this server instance.')
                    return
                if len(mdata) == 5:
                    if is_player(server, mdata[4].lower(), username) is False:
                        pc.notice_(server, username, "[DuckHunt] * You haven't played yet.")
                        return
                    duckstats(server, mdata[4].lower(), username, username)
                    return
                if len(mdata) > 5:
                    if is_player(server, mdata[4].lower(), mdata[5]) is False:
                        pc.notice_(server, username, "[DuckHunt] * " + mdata[5].decode() + " hasn't played yet.")
                        return
                    pusername = player_case(server, mdata[4], mdata[5])
                    duckstats(server, mdata[4].lower(), username, pusername.encode())
                    return
                return
        # --------------------------------------------------------------------------------------------------------------
        # /msg duckhunt boost #channel player
        if mdata[3].lower() == b':boost' and pc.is_admin(server, dusername) is True:
            if len(mdata) != 6:
                pc.notice_(server, username, '[DuckHunt] * Invalid input. Use: /msg ' + rdata[server, 'botname'] + ' boost <channel> <player name>')
                return
            if b'#' not in mdata[4]:
                pc.notice_(server, username, '[DuckHunt] * Invalid request. Channel name must contain a hash "#channel"')
                return
            chan = mdata[4].decode()
            chan = chan.lower()
            if pc.istok(rdata[server, 'channels'], chan, ',') is False:
                pc.notice_(server, username, '[DuckHunt] * Invalid input. Channel ' + mdata[4].decode() + ' is not a DuckHunt channel on this server instance.')
                return
            if pc.is_on_chan(server, mdata[4], mdata[5]) is False:
                pc.notice_(server, username, '[DuckHunt] * ' + mdata[5].decode() + ' is not in the channel.')
                return
            if is_player(server, mdata[4].lower(), mdata[5]) is False:
                pc.notice_(server, username, '[DuckHunt] * ' + mdata[5].decode() + " hasn't played yet.")
                return
            pusername = player_case(server, mdata[4], mdata[5])
            player_boost(server, mdata[4].lower(), pusername)
            return
        # --------------------------------------------------------------------------------------------------------------
        # /msg duckhunt reset #channel
        if mdata[3].lower() == b':reset' and pc.is_botmaster(dusername) is True:
            if len(mdata) != 5:
                pc.notice_(server, username, '[DuckHunt] * Invalid input. Use: /msg ' + rdata[server, 'botname'] + ' reset <channel>')
                return
            if b'#' not in mdata[4]:
                pc.notice_(server, username, '[DuckHunt] * Invalid request. Channel name must contain a hash "#channel"')
                return
            chan = mdata[4].decode()
            chan = chan.lower()
            if pc.istok(rdata[server, 'channels'], chan, ',') is False:
            # if chan not in rdata[server, 'channels']:
                pc.notice_(server, username, '[DuckHunt] * Invalid input. Channel ' + mdata[4].decode() + ' is not a DuckHunt channel on this server instance.')
                return
            stat_reset(server, chan)
            pc.notice_(server, username, '[DuckHunt] * Reset complete!')
            return
        # --------------------------------------------------------------------------------------------------------------
        # /msg duckhunt rules <channel> <name> <args>
        if mdata[3].lower() == b':rules' and pc.is_botmaster(dusername) is True:
            if len(mdata) == 4 or len(mdata) < 7 or len(mdata) > 7:
                pc.notice_(server, username, '[DuckHunt] * Invalid input. Use: /msg ' + rdata[server, 'botname'] + ' rules <channel> <rule> <args>')
                return
            if len(mdata) == 7:
                try:
                    tchan = mdata[4].decode()
                    tchan = tchan.lower()
                    tchan = tchan.replace('#', '')
                    if pc.gettok(rdata[server, tchan]['rules'], 1, ','):
                        dchannel = tchan
                except KeyError:
                    pc.notice_(server, username, '[DuckHunt] * Invalid input. Channel ' + mdata[4].decode() + ' is not a DuckHunt channel on this server instance.')
                    return
                # /msg duckhunt rules <channel> gunricochet <args> ---------------------------------------------------------------
                if mdata[5].lower() == b'gunricochet':
                    if mdata[6].lower() == b'0':
                        if str(game_rules(server, dchannel, 'gunricochet')) == '0':
                            pc.notice_(server, username, '[DuckHunt] * Bullet ricochet is already turned off.')
                        game_rules(server, dchannel, 'gunricochet', '0')
                        pc.notice_(server, username, '[DuckHunt] * Bullet ricochet has been turned OFF at: 0%')
                        return
                    mdata6 = mdata[6].decode()
                    if mdata6.isnumeric() is False or isinstance(str(mdata6), float) is True:
                        pc.notice_(server, username, '[DuckHunt] * Invalid request: Bullet ricochet value must be an integer.')
                        return
                    game_rules(server, dchannel, 'gunricochet', str(mdata6))
                    pc.notice_(server, username, '[DuckHunt] * Bullet ricochet has been set to ON at: ' + str(mdata6) + '%.')
                    return
                # /msg duckhunt rules <channel> thebushes <args> -----------------------------------------------------------------
                if mdata[5].lower() == b'thebushes':
                    if mdata[6].lower() == b'0':
                        if str(game_rules(server, dchannel, 'thebushes')) == '0':
                            pc.notice_(server, username, '[DuckHunt] * Searching the bushes is already turned off.')
                        game_rules(server, dchannel, 'thebushes', '0')
                        pc.notice_(server, username, '[DuckHunt] * Searching the bushes has been turned OFF at: 0%')
                        return
                    mdata6 = mdata[6].decode()
                    if mdata6.isnumeric() is False or isinstance(str(mdata6), float) is True:
                        pc.notice_(server, username, '[DuckHunt] * Invalid request: Searching the bushes value must be an integer.\r\n')
                        return
                    game_rules(server, dchannel, 'thebushes', str(mdata6))
                    pc.notice_(server, username, '[DuckHunt] * Searching the bushes has been set to ON at: ' + str(mdata6) + '%.\r\n')
                    return
                # /msg duckhunt rules <channel> gunconf <args> -------------------------------------------------------------------
                if mdata[5].lower() == b'gunconf':
                    if mdata[6].lower() == b'on':
                        if game_rules(server, dchannel, 'gunconf') == 'on':
                            pc.notice_(server, username, '[DuckHunt] * Gun confiscation is already turned on.')
                            return
                        game_rules(server, dchannel, 'gunconf', 'on')
                        pc.notice_(server, username, '[DuckHunt] * Gun confiscation has been turned on.')
                        return
                    if mdata[6].lower() == b'off':
                        if game_rules(server, dchannel, 'gunconf') == 'off':
                            pc.notice_(server, username, '[DuckHunt] * Gun confiscation is already turned off.')
                            return
                        game_rules(server, dchannel, 'gunconf', 'off')
                        pc.notice_(server, username, '[DuckHunt] * Gun confiscation has been turned off.')
                        return
                # /msg duckhunt rules <channel> infammo <args> -------------------------------------------------------------------
                if mdata[5].lower() == b'infammo':
                    if mdata[6].lower() == b'on':
                        if game_rules(server, dchannel, 'infammo') == 'on':
                            pc.notice_(server, username, '[DuckHunt] * Infinite ammo is already turned on.')
                            return
                        game_rules(server, dchannel, 'infammo', 'on')
                        pc.notice_(server, username, '[DuckHunt] * Infinite ammo has been turned on.')
                        return
                    if mdata[6].lower() == b'off':
                        if game_rules(server, dchannel, 'infammo') == 'off':
                            pc.notice_(server, username, '[DuckHunt] * Infinite ammo is already truend off.')
                            return
                        game_rules(server, dchannel, 'infammo', 'off')
                        pc.notice_(server, username, '[DuckHunt] * Infinite ammo has been turned off.')
                        return
                # /msg duckhunt rules <channel> bang <args> ----------------------------------------------------------------------
                if mdata[5].lower() == b'bang':
                    if mdata[6].lower() == b'on':
                        if game_rules(server, dchannel, 'bang') == 'on':
                            pc.notice_(server, username, '[DuckHunt] * !bang command set is already enabled.')
                            return
                        game_rules(server, dchannel, 'bang', 'on')
                        pc.notice_(server, username, '[DuckHunt] * !bang command set has been enabled.')
                        return
                    if mdata[6].lower() == b'off':
                        if game_rules(server, dchannel, 'bang') == 'off':
                            pc.notice_(server, username, '[DuckHunt] * !bang command set is already disabled.')
                            return
                        if game_rules(server, dchannel, 'bef') == 'off':
                            pc.notice_(server, username, '[DuckHunt] * Invalid request: !bef command set is also turned off. First enable !bef, then try again.')
                            return
                        game_rules(server, dchannel, 'bang', 'off')
                        pc.notice_(server, username, '[DuckHunt] * !bang command set has been disabled.')
                        return
                # /msg duckhunt rules <channel> bef <args> -----------------------------------------------------------------------
                if mdata[5].lower() == b'bef':
                    if mdata[6].lower() == b'on':
                        if game_rules(server, dchannel, 'bef') == 'on':
                            pc.notice_(server, username, '[DuckHunt] * !bef command set is already enabled.')
                            return
                        game_rules(server, dchannel, 'bef', 'on')
                        pc.notice_(server, username, '[DuckHunt] * !bef command set has been enabled.')
                        return
                    if mdata[6].lower() == b'off':
                        if game_rules(server, dchannel, 'bef') == 'off':
                            pc.notice_(server, username, '[DuckHunt] * !bef command set is already disabled.')
                            return
                        if game_rules(server, dchannel, 'bang') == 'off':
                            pc.notice_(server, username, '[DuckHunt] * Invalid request: !bang command set is also turned off. First enable !bang, then try again.')
                            return
                        game_rules(server, dchannel, 'bef', 'off')
                        pc.notice_(server, username, '[DuckHunt] * !bef command set has been disabled.')
                        return
            # /msg duckhunt rules <channel> camping <ducks^time> -------------------------------------------------------------
            # ducks and time must be whole numbers. Time is interpreted in hours
            if len(mdata) == 7 and mdata[5].lower() == b'camping':
                if mdata[6].decode() == '0^0' and game_rules(server, dchannel, 'camping') == 'off':
                    pc.notice_(server, username, '[DuckHunt] * Free camping is already turned on.')
                    return
                val = mdata[6].decode()
                if pc.numtok(val, '^') != 2:
                    pc.notice_(server, username, '[DuckHunt] * Invalid data, value must be in a token: X^Y')
                    return
                tokval = val.split('^')
                if tokval[0].isnumeric() is False or tokval[1].isnumeric() is False or isinstance(tokval[0], float) is True or isinstance(tokval[1], float) is True:
                    pc.notice_(server, username, '[DuckHunt] * Invalid data, values X^Y must be whole numbers.')
                    return
                game_rules(server, dchannel, 'camping', val)
                if tokval[0] == '0':
                    pc.notice_(server, username, '[DuckHunt] * Camping permits disabled. Free camping has been turned ON.')
                else:
                    pc.notice_(server, username, '[DuckHunt] * Free camping has been disabled. Camping permits are now required after ' + tokval[0] + ' ducks in ' + tokval[1] + ' hours.')
                return

    return

# ======================================================================================================================
# DuckHunt functions
# ======================================================================================================================
# Eventually put a list here?

# DuckHunt control function ============================================================================================
# duckhunt('serverid', '#channel', <args>, <ext=''>)
async def duckhunt(server, channel, args, ext=''):
    global rdata
    chan = channel.replace('#', '')

    if args == 'start':
        rdata[server, chan]['game'] = True
        rdata[server, chan]['timer'] = pc.cputime()
        mprint(f"{server} * Super DuckHunt {rdata['pversion']} has started up on {channel} at {pc.ctime()} on {pc.cdate()}")

        pc.privmsg_(server, channel.encode(), 'Super Duck-Hunt ' + rdata['pversion'] + ' is now ON.')

        rdata[server, chan]['thread'] = threading.Thread(target=ducktimer, args=(server, channel,), daemon=True)
        rdata[server, chan]['thread'].start()

    if args == 'stop':
        rdata[server, chan]['game'] = False
        rdata[server, chan]['timer'] = '0'
        mprint(f"{server} * Super DuckHunt {rdata['pversion']} has stopped on {channel} at {pc.ctime()} on {pc.cdate()}")
        pc.privmsg_(server, channel.encode(), 'Super Duck-Hunt ' + rdata['pversion'] + ' is now OFF.')
        rdata[server, chan]['thread'].join()

# Game rules control ===================================================================================================
# game_rules(<rule>, <on/off>)
def game_rules(server, channel, rule, args=''):
    global rdata
    chan = channel.replace('#', '')
    chan = chan.lower()

    rt = 0
    # game_rules('serverid', '#channel', 'msg', 'username')
    if rule == 'msg':
        confgun = 'Gun confiscation: ' + str(pc.gettok(rdata[server, chan]['rules'], 2, ',')).upper()
        ricogun = 'Bullets ricochet: ON'
        if str(pc.gettok(rdata[server, chan]['rules'], 0, ',')) == '0':
            ricogun = 'Bullets ricochet: OFF'
        searchbush = 'Searching the bushes: ON'
        if str(pc.gettok(rdata[server, chan]['rules'], 1, ',')) == '0':
            searchbush = 'Searching the bushes: OFF'
        ammomode = 'Ammo supply: NORMAL'
        if pc.gettok(rdata[server, chan]['rules'], 3, ',') == 'on':
            ammomode = 'Ammo supply: INFINITE'
        if pc.gettok(rdata[server, chan]['rules'], 4, ',') == 'off':
            ammomode = 'Bread supply: NORMAL'
            if pc.gettok(rdata[server, chan]['rules'], 3, ',') == 'on':
                ammomode = 'Bread supply: INFINITE'
        gamemode = 'Game mode: NORMAL'
        if pc.gettok(rdata[server, chan]['rules'], 4, ',') == 'off':
            gamemode = 'Game mode: NO GUNS'
        if pc.gettok(rdata[server, chan]['rules'], 5, ',') == 'off':
            gamemode = 'Game mode: HUNTING ONLY'
        # campmode = X^TIME
        # free camping = 0^0
        # permit camping = X^TIME
        #   X is number allowed before permit is required
        #   TIME is X is hours
        campmode = pc.gettok(rdata[server, chan]['rules'], 6, ',').split('^')
        camping = 'Camping: FREE CAMPING'
        if campmode[0] != '0':
            camping = 'Camping: PERMIT REQUIRED (Limit: ' + campmode[0] + ' ducks in ' + campmode[1] + ' hours.)'
        # player fatigue
        fatiguemode = 'Player fatigue: ON'
        if pc.gettok(rdata[server, chan]['rules'], 7, ',') == 'off':
            fatiguemode = 'Player fatigue: OFF'
        # if data3 == b'!rules' and datarelay is True:
        #    irc.send(b'PRIVMSG ' + duckchan + b' :[' + duckchan + b' Super-DuckHunt In-Game Rules:] ' + confgun.encode() + b' | ' + ricogun.encode() + b' | ' + searchbush.encode() + b' | ' + ammomode.encode() + b' | ' + gamemode.encode() + b'\r\n')
        #    continue
        # irc.send(b'NOTICE ' + username + b' :[' + duckchan + b' Super-DuckHunt In-Game Rules:] ' + confgun.encode() + b' | ' + ricogun.encode() + b' | ' + searchbush.encode() + b' | ' + ammomode.encode() + b' | ' + gamemode.encode() + b'\r\n')
        if game_rules(server, channel.lower(), 'bang') == 'on' and game_rules(server, channel.lower(), 'bef') == 'on':
            pc.notice_(server, args.encode(), '[DuckHunt] In-Game Rules for ' + channel + ': ' + gamemode + ' | ' + confgun + ' | ' + ricogun + ' | ' + searchbush + ' | ' + ammomode + ' | ' + camping + ' | ' + fatiguemode)
            return
        if game_rules(server, channel.lower(), 'bang') == 'off':
            pc.notice_(server, args.encode(), '[DuckHunt] In-Game Rules for ' + channel + ': ' + gamemode + ' | ' + searchbush + ' | ' + ammomode + ' | ' + camping + ' | ' + fatiguemode)
            return
        if game_rules(server, channel.lower(), 'bef') == 'off':
            pc.notice_(server, args.encode(), '[DuckHunt] In-Game Rules for ' + channel + ': ' + gamemode + ' | ' + confgun + ' | ' + ricogun + ' | ' + searchbush + ' | ' + ammomode + ' | ' + camping + ' | ' + fatiguemode)
            return
        return
    elif rule == 'gunricochet':
        rt = 0
    elif rule == 'thebushes':
        rt = 1
    elif rule == 'gunconf':
        rt = 2
    elif rule == 'infammo':
        rt = 3
    elif rule == 'bang':
        rt = 4
    elif rule == 'bef':
        rt = 5
    elif rule == 'camping':
        rt = 6
    elif rule == 'fatigue':
        rt = 7
    else:
        return 0

    if args == '':
        if rt == 6:
            tokval = pc.gettok(rdata[server, chan]['rules'], rt, ',').split('^')
            if tokval[0] == '0':
                return 'off'
            else:
                return 'on'
        else:
            return pc.gettok(rdata[server, chan]['rules'], rt, ',')
    if args != '':
        newdat = pc.reptok(rdata[server, chan]['rules'], rt, ',', str(args))
        pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'rules', newdat)
        rdata[server, chan]['rules'] = newdat
        return 1
    return 0

# Duck timer and 'main' loop ===========================================================================================
# ducktimer('serverid', '#channel')
def ducktimer(server, channel):
    global rdata
    chan = str(channel.replace('#', '')).lower()
    # duckid = 0

    while rdata[server, chan]['game'] is True:
        pc.bot_sleep(0.01)
        if rdata[server, chan]['duckhunt'] is False:
            break

        # Check total shot timers and hour/day/week/month for changes etc
        # New hour - hourly resets
        if str(pc.chour()) != rdata[server, chan]['hour']:
            mprint(f"It's a new hour!")
            rdata[server, chan]['hour'] = str(pc.chour())
            pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'hour', str(pc.chour()))
            # reset hourly stats

            # hourly camp count reduction ------------------------------------------------------------------------------
            # every hour that passes, all players that have a camp count, the number of ducks is reduced by 2.
            # only works for users with xp less than or equal to 1500 xp.
            if rdata[server, chan]['camp_count'] != '0':
                cctok = rdata[server, chan]['camp_count'].split(',')
                newcc = '0'
                for x in range(len(cctok)):
                    usern = pc.gettok(cctok[x], 0, '^')  # username
                    usert = pc.gettok(cctok[x], 1, '^')  # camp count timer
                    userc = pc.gettok(cctok[x], 2, '^')  # camp count value
                    xp = duckinfo(server, channel, usern, 'xp')
                    if int(xp) <= 1500 and int(userc) > 2:
                        userc = int(userc) - 2
                        repcc = usern + '^' + str(usert) + '^' + str(userc)
                        if newcc != '0':
                            newcc = newcc + ',' + repcc
                        if newcc == '0':
                            newcc = repcc
                        continue
                    else:
                        if newcc != '0':
                            newcc = newcc + ',' + cctok[x]
                        if newcc == '0':
                            newcc = cctok[x]
                        continue
                rdata[server, chan]['camp_count'] = newcc
                pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'camp_count', newcc)

        # New day - daily resets
        if str(pc.cday()) != rdata[server, chan]['day']:
            mprint(f"It's a new day!")
            rdata[server, chan]['day'] = str(pc.cday())
            pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'day', str(pc.cday()))
            # reset daily total stats
            t_day = rdata[server, chan]['top_stat']['daily'].split('^')
            pc.privmsg_(server, channel.encode(), "It's a new day! Stats yesterday: [Ducks Shot: " + str(t_day[0]) + "][Ducks Befriended: " + str(t_day[1]) + "] Daily stats have been reset for a new day!")
            t_stat(server, channel, 'reset', 'day')

        # New week - weekly resets
        if str(pc.cweek()) != rdata[server, chan]['week']:
            mprint(f"It's a new week!")
            rdata[server, chan]['week'] = str(pc.cweek())
            pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'week', str(pc.cweek()))
            # reset weekly total stats
            t_week = rdata[server, chan]['top_stat']['weekly'].split('^')
            pc.privmsg_(server, channel.encode(), "It's a new week! Stats last week: [Ducks Shot: " + str(t_week[0]) + "][Ducks Befriended: " + str(t_week[1]) + "] Weekly stats have been reset for a new day!")
            t_stat(server, channel, 'reset', 'week')

        # New Month - monthly resets
        if str(pc.cmonth()) != rdata[server, chan]['month']:
            mprint(f"It's a new month!")
            rdata[server, chan]['month'] = str(pc.cmonth())
            pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'month', str(pc.cmonth()))
            # reset monthly total stats
            t_month = rdata[server, chan]['top_stat']['monthly'].split('^')
            pc.privmsg_(server, channel.encode(), "It's a new month! Stats last month: [Ducks Shot: " + str(t_month[0]) + "][Ducks Befriended: " + str(t_month[1]) + "] Monthly stats have been reset for a new month!")
            t_stat(server, channel, 'reset', 'month')

        # New Year = yearly resets
        if str(pc.cyear()) != rdata[server, chan]['year']:
            mprint(f"It's a new year!")
            rdata[server, chan]['year'] = str(pc.cyear())
            pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'year', str(pc.cyear()))

        # check flood timers here
        if rdata[server, chan]['flood_check'] == 'on':
            # flood control is not activated, time window reached, reset counts
            if rdata[server, chan]['flood_cont'] is False:
                f_time = pc.cputime() - float(rdata[server, chan]['flood_time'])
                if round(f_time) >= 20:
                    rdata[server, chan]['flood_time'] = pc.cputime()
                    rdata[server, chan]['flood'] = 0
            # flood control is activated, check time and deactivate when time window reached
            if rdata[server, chan]['flood_cont'] is True:
                f_time = pc.cputime() - float(rdata[server, chan]['flood_timer'])
                if round(f_time) >= 45:
                    rdata[server, chan]['flood_time'] = pc.cputime()
                    rdata[server, chan]['flood'] = 0
                    rdata[server, chan]['flood_cont'] = False
                    pc.privmsg_(server, channel.encode(), '\x033* Flood Control Deactivated *\x03')

        # Determine if its time to spawn a duck
        calc = pc.cputime() - float(rdata[server, chan]['timer'])
        if calc >= rdata[server, chan]['spawntime'] and ducksdata(server, channel) < rdata[server, chan]['maxducks']:
            rdata[server, chan]['timer'] = pc.cputime()
            asyncio.run(spawnduck(server, channel))

        # Check flytimes of any existing ducks
        for x in range(len(rdata[server, chan]['duck'])):

            # duckX is not flying, move on to the next.
            if x == 6:  # IDK?
                break
            # print(f'Duck {x}...')
            if rdata[server, chan]['duck'][x] == '0':
                continue

            # duckX is flying, check flytime
            # rdata[server, chan]['duck'][X] = time,type,hp,fear
            # sptime = float(pc.gettok(rdata[server, chan]['duck'][x], 0, ','))
            math = pc.cputime() - float(pc.gettok(rdata[server, chan]['duck'][x], 0, ','))
            # print(f'{math} Time')
            if math >= float(rdata[server, chan]['flytime']):
                asyncio.run(fleeduck(server, channel, x))
                continue
            # Next duck
            continue
        # continue timer loop
        continue
    return

# ======================================================================================================================
# returns the total number of spawned ducks for channel on server
def ducksdata(server, channel):
    global rdata
    chan = str(channel.replace('#', '')).lower()

    t = 0
    for x in range(len(rdata[server, chan]['duck'])):
        # print(f'Duck {x}...')
        # IDK??
        if x == 6:
            print(f"Duck 6??: {rdata[server, chan]['duck']}")
            del rdata[server, chan]['duck']['0']
            break
        if rdata[server, chan]['duck'][x] == '0':
            continue
        else:
            t += 1
            continue
    return t

# Main duck spawn function =============================================================================================
# spawnduck('serverid', '#channel') - spawns a random duck to channel
# spawnduck('serverid', '#channel', 'gold') - spawns golden duck
# spawnduck('serverid', '#channel', 'normal') = spawns a normal duck
# rdata[server, chan]['duck'][x] = time,type,hp,fear
async def spawnduck(server, channel, dtype=''):
    global rdata
    chan = str(channel.replace('#', '')).lower()

    # reset duckfear if no ducks are present
    if ducksdata(server, channel) == 0:
        rdata[server, chan]['fear_factor'] = False

    for x in range(len(rdata[server, chan]['duck'])):
        if rdata[server, chan]['duck'][x] == '0':
            if dtype == '':
                if pc.rand(0, 100) <= rdata[server, chan]['duckgold']:
                    # DIFFICULTY SETTINGS PT. 1 #######################################################################
                    # Golden duck difficulty is determined by the pc.rand(5, 8)
                    # pc.rand(min HP, max HP)
                    #       5 = minimum HP acceptable (easier golden ducks)
                    #       8 = highest golden HP acceptable (harder ducks)
                    # To alter difficulty change these numbers. lowest HP must be at least 3.
                    # MUST ALSO CHANGE THE 2ND OPTION FURTHER DOWN PT.2
                    # MODIFY BELOW THIS LINE ------------------------------------------------------>
                    dkhp = pc.rand(4, 8)  # Set the golden ducks HP
                    rdata[server, chan]['duck'][x] = str(pc.cputime()) + ',' + 'gold,' + str(dkhp) + ',0'  # assign duck info
                    rdata[server, chan]['golduckxp'][x] = dkhp  # storage of original HP for variable xp purposes
                    # #################################################################################################
                else:
                    rdata[server, chan]['duck'][x] = str(pc.cputime()) + ',' + 'normal,1,0'
            if dtype == 'gold':
                # DIFFICULTY SETTINGS PT. 2 ###########################################################################
                # Below setting must match the PT. 1 setting in pc.rand(X, X) ----------------->
                dkhp = pc.rand(4, 8)
                rdata[server, chan]['duck'][x] = str(pc.cputime()) + ',' + 'gold,' + str(dkhp) + ',0'
                rdata[server, chan]['golduckxp'][x] = dkhp
                # #####################################################################################################
            if dtype == 'normal':
                rdata[server, chan]['duck'][x] = str(pc.cputime()) + ',' + 'normal,1,0'

            pc.privmsg_(server, channel.encode(), b"\x0314-.,\xc2\xb8\xc2\xb8.-\xc2\xb7\xc2\xb0'`'\xc2\xb0\xc2\xb7-.,\xc2\xb8\xc2\xb8.-\xc2\xb7\xc2\xb0'`'\xc2\xb0\xc2\xb7\x0f \x02\\_O<\x02   \x0314QUACK\x0f")
            return 1
        continue
    return 0

# Duck flies away ======================================================================================================
# fleeduck('serverid', '#channel', X)
# Have duckX fly away and disappear. (see scareduck for frightened ducks)
async def fleeduck(server, channel, duckid):
    global rdata
    chan = str(channel.replace('#', '')).lower()

    rdata[server, chan]['duck'][int(duckid)] = '0'
    # reset duckfear if no ducks are present
    if ducksdata(server, channel) == 0:
        rdata[server, chan]['fear_factor'] = False

    pc.privmsg_(server, channel.encode(), b"A duck flies away.     \x0314\xc2\xb7\xc2\xb0'`'\xc2\xb0-.,\xc2\xb8\xc2\xb8.\xc2\xb7\xc2\xb0'`")
    return

# Duck scared away =====================================================================================================
# scareduck('serverid', '#channel', X)
# Have one or all ducks get scared and fly away
async def scareduck(server, channel, duckid=''):
    global rdata

    # scareduck('serverid', '#channel') - Scare all ducks
    if duckid == '':
        for x in range(len(rdata[server, chan]['duck'])):
            rdata[server, chan]['duck'][x] = '0'
            continue
        pc.privmsg_(server, channel.encode(), b"\x034Frightened by so much noise, all ducks in the area have fled.\x03     \x0314\xc2\xb7\xc2\xb0'`'\xc2\xb0-.,\xc2\xb8\xc2\xb8.\xc2\xb7\xc2\xb0'`")
        return

    # scareduck('serverid', '#channel', duckid) - Scare one duck
    else:
        rdata[server, chan]['duck'][int(duckid)] = '0'
        pc.privmsg_(server, channel.encode(), b"\x034Frightened by so much noise, a duck in the area has fled.\x03     \x0314\xc2\xb7\xc2\xb0'`'\xc2\xb0-.,\xc2\xb8\xc2\xb8.\xc2\xb7\xc2\xb0'`")
        return

# ======================================================================================================================
# Player data control
# ctrl_data('serverid', '#channel', 'username', 'control name', args='')
# Controls the storage and handling for controlled statuses: gun confiscation, disarmed, bombed and duck_jam
def ctrl_data(server, channel, user, ctrl_name, args='', data=''):
    global rdata
    duser = user
    dchannel = channel.lower()
    chan = dchannel.replace('#', '')

    # Jammed Guns ------------------------------------------------------------------------------------------------------
    if ctrl_name == 'jammed':

        # ctrl_data('serverid', '#channel', 'username', 'jammed', 'add') -----------------------------------------------
        # Adds user to the jammed gun list
        if args == 'add':
            if rdata[server, chan]['jammed'] == '0':
                rdata[server, chan]['jammed'] = duser
                pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'jammed', rdata[server, chan]['jammed'])
                return 1
            else:
                tok = rdata[server, chan]['jammed']
                rdata[server, chan]['jammed'] = tok + ',' + duser
                pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'jammed', rdata[server, chan]['jammed'])
                return 1
        # ctrl_data('serverid', '#channel', 'username', 'jammed', 'rem') -----------------------------------------------
        # removes user from the jammed gun list
        if args == 'rem':
            if rdata[server, chan]['jammed'] == duser or pc.numtok(rdata[server, chan]['jammed'], ',') == 1:
                rdata[server, chan]['jammed'] = '0'
                pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'jammed', rdata[server, chan]['jammed'])
                return 1
            else:
                token = rdata[server, chan]['jammed'].split(',')
                newstring = '0'
                for x in range(len(token)):
                    if token[x] == duser:
                        continue
                    else:
                        if newstring != '0':
                            newstring = newstring + ',' + token[x]
                            continue
                        else:
                            newstring = token[x]
                            continue
                rdata[server, chan]['jammed'] = newstring
                pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'jammed', rdata[server, chan]['jammed'])
                return 1
    # Duck Jam (used with gun jamming) ---------------------------------------------------------------------------------
    # This is used to prevent the gun from jamming twice in a row
    if ctrl_name == 'duck_jam':

        # ctrl_data('serverid', '#channel', 'username', 'duck_jam', 'add')
        # add user to duck_jam list
        if args == 'add':
            if rdata[server, chan]['duck_jam'] == '0':
                rdata[server, chan]['duck_jam'] = duser
                pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'duck_jam', rdata[server, chan]['duck_jam'])
                return 1
            else:
                tok = rdata[server, chan]['duck_jam']
                rdata[server, chan]['duck_jam'] = tok + ',' + duser
                pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'duck_jam', rdata[server, chan]['duck_jam'])
                return 1

        # ctrl_data('serverid', '#channel', 'username', 'duck_jam', 'rem')
        # remove user from duck_jam list
        if args == 'rem':
            if rdata[server, chan]['duck_jam'] == duser:
                rdata[server, chan]['duck_jam'] = '0'
                pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'duck_jam', rdata[server, chan]['duck_jam'])
                return 1
            else:
                token = rdata[server, chan]['duck_jam'].split(',')
                newstring = '0'
                for x in range(len(token)):
                    if token[x] == duser:
                        continue
                    else:
                        if newstring != '0':
                            newstring = newstring + ',' + token[x]
                            continue
                        else:
                            newstring = token[x]
                            continue
                rdata[server, chan]['duck_jam'] = newstring
                pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'duck_jam', rdata[server, chan]['duck_jam'])
                return 1
    # Camping Counter --------------------------------------------------------------------------------------------------
    # Camping data: username^time^kills
    if ctrl_name == 'camp_count':

        # ctrl_data('serverid', '#channel', 'username', 'camp_count') --------------------------------------------------
        # returns True if username exists in the camp count list
        if args == '':
            if pc.istok_n(rdata[server, chan]['camp_count'], duser, ',', '^', 0) is True:
                return True
            else:
                return False

        # ctrl_data('serverid', '#channel', 'username', 'camp_count', 'add') -------------------------------------------
        # adds username to the camp count list with a camp count of 1
        if args == 'add':
            tok = duser + '^' + str(pc.cputime()) + '^1'
            if rdata[server, chan]['camp_count'] == '0':
                rdata[server, chan]['camp_count'] = tok
                pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'camp_count', rdata[server, chan]['camp_count'])
                return 1
            else:
                tokl = rdata[server, chan]['camp_count']
                rdata[server, chan]['camp_count'] = tokl + ',' + tok
                pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'camp_count', rdata[server, chan]['camp_count'])
                return 1

        # ctrl_data('serverid', '#channel', 'username', 'camp_count', 'edit', 'data') ----------------------------------
        # overwrites username entry in camp count list with new 'data'
        if args == 'edit':
            token = rdata[server, chan]['camp_count'].split(',')
            for x in range(len(token)):
                if pc.gettok(token[x], 0, '^') == duser:
                    tok = token[x].split('^')
                    counts = str(data)
                    # ntime = str(pc.cputime())
                    ntime = pc.gettok(token[x], 1, '^')
                    newtok = tok[0] + '^' + ntime + '^' + counts
                    reptok = rdata[server, chan]['camp_count'].replace(token[x], newtok)
                    rdata[server, chan]['camp_count'] = reptok
                    pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'camp_count', reptok)
                    return 1
                else:
                    continue
            return -1

        # ctrl_data('serverid', '#channel', 'username', 'camp_count', 'rem') -------------------------------------------
        # removes a username from the camp count list
        if args == 'rem':
            if pc.numtok(rdata[server, chan]['camp_count'], ',') == 1:
                rdata[server, chan]['camp_count'] = '0'
                pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'camp_count', '0')
                return 1
            else:
                token = rdata[server, chan]['camp_count'].split(',')
                newstring = '0'
                for x in range(len(token)):
                    if pc.gettok(token[x], 0, '^') == duser:
                        continue
                    else:
                        if newstring != '0':
                            newstring = newstring + ',' + token[x]
                            continue
                        else:
                            newstring = token[x]
                            continue
                rdata[server, chan]['camp_count'] = newstring
                pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'camp_count', newstring)
                return 1

    # Gun Confiscation -------------------------------------------------------------------------------------------------
    if ctrl_name == 'confiscated':

        # ctrl_data('serverid', '#channel', 'username', 'confiscated') -------------------------------------------------
        # returns True if username exists in the confiscated guns list
        if args == '':
            if pc.iistok(rdata[server, chan]['confiscated'], duser, ',') is True:
                return True
            else:
                return False
        # ctrl_data('serverid', '#channel', 'username', 'confiscated', 'add') ------------------------------------------
        # adds user name to confiscated list (name must not already exist or it will be doubled)
        if args == 'add':
            if rdata[server, chan]['confiscated'] == '0':
                rdata[server, chan]['confiscated'] = duser
                pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'confiscated', rdata[server, chan]['confiscated'])
                return 1
            else:
                tok = rdata[server, chan]['confiscated']
                rdata[server, chan]['confiscated'] = tok + ',' + duser
                pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'confiscated', rdata[server, chan]['confiscated'])
                return 1
        # ctrl_data('serverid', '#channel', 'username', 'confiscated', 'rem') ------------------------------------------
        # remove user name from confiscated list, if it exists in the list
        if args == 'rem':
            if rdata[server, chan]['confiscated'] == duser:
                rdata[server, chan]['confiscated'] = '0'
                pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'confiscated', rdata[server, chan]['confiscated'])
                return 1
            else:
                token = rdata[server, chan]['confiscated'].split(',')
                newstring = '0'
                for x in range(len(token)):
                    if token[x] == duser:
                        continue
                    else:
                        if newstring != '0':
                            newstring = newstring + ',' + token[x]
                            continue
                        else:
                            newstring = token[x]
                            continue
                rdata[server, chan]['confiscated'] = newstring
                pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'confiscated', rdata[server, chan]['confiscated'])
                return 1
        # ctrl_data('serverid', '#channel', 'username', 'confiscated', 'clear')
        # Clears the confiscation list (for !rearm all)
        if args == 'clear':
            rdata[server, chan]['confiscated'] = '0'
            pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'confiscated', rdata[server, chan]['confiscated'])
            return 1
        return 0

    # Disarmed Status (new!) -------------------------------------------------------------------------------------------
    # This is a permanent or timed gun confiscation. Player will not be able to purchase gun back from the shop.
    # !disarm is the only admin command that will add this status.
    # !rearm is the only admin command that will remove this status.

    # Bombed Status ----------------------------------------------------------------------------------------------------
    # This is a permanent version of 'soggy' that happens when players are the target of !bomb.
    # !bomb <username> is the only user command that will add this status.
    # !shop 12 or !swim are the only user commands that will remove this status.

    # Duck Bomb List ---------------------------------------------------------------------------------------------------
    # rdata[server, chan]['duck_bomb'] = Username1^Bombs^Time,Username2^Bombs^Time,Username3^Bombs^Time,etc
    # This is used to keep track of the number of bombs a player can use in the 24 hour window.
    # Using !bomb is the only command that will add a user to this list for 24 hours.
    # There are no user commands to remove from the list, after 24 hours, user is removed from the list.
    if ctrl_name == 'duck_bomb':

        # ctrl_data('serverid', '#channel', 'username', 'duck_bomb') ---------------------------------------------------
        # returns True if user exists in the duck bomb list
        if args == '':
            if pc.gettok_n(rdata[server, chan]['duck_bomb'], user, ',', '^', 0) is True:
                return True
            else:
                return False

        # ctrl_data('serverid', '#channel', 'username', 'duck_bomb', 'add')
        # Adds a new user to the list user must not exist in the duck_bomb list (see 'edit' below)
        if args == 'add':
            # build token
            bombs = dbcount(server, channel, user) - 1
            token = ''
            if rdata[server, chan]['duck_bomb'] == '0':
                token = user + '^' + str(bombs) + '^' + str(pc.cputime())
            if rdata[server, chan]['duck_bomb'] != '0':
                tok = user + '^' + str(bombs) + '^' + str(pc.cputime())
                token = rdata[server, chan]['duck_bomb'] + ',' + tok
            pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'duck_bomb', token)
            rdata[server, chan]['duck_bomb'] = token
            return 1

        # ctrl_data('serverid', '#channel', 'username', 'duck_bomb', 'edit', bombcount)
        # Edits an existing duck_bomb entry bomb count
        # username must already exist in duck_bomb list
        if args == 'edit':
            token = rdata[server, chan]['duck_bomb'].split(',')
            for x in range(len(token)):
                if pc.gettok(token[x], 0, '^') == user:
                    tok = token[x].split('^')
                    bombs = str(data)
                    newtok = tok[0] + '^' + bombs + '^' + tok[2]
                    mprint(f'newtok: {newtok}')
                    reptok = rdata[server, chan]['duck_bomb'].replace(token[x], newtok)
                    rdata[server, chan]['duck_bomb'] = reptok
                    pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'duck_bomb', reptok)
                    return 1
                else:
                    continue
            return -1

# Timed effects and timed inventory ====================================================================================
# time_data('serverid', '#channel', 'username', <effect/item name>, <args='', <data=''>)
# Porting this from v1.1.4 to zCore would not work and had to
# write a new function to fit into the system.
# This is a combination of data_check() and iecheck() from v1.1.4
# rdata['serverid', 'channel']['item/effect']['username'] = pc.cputime() OR 'data'
def time_data(server, channel, user, eff_name, args='', data=''):
    global rdata
    dchannel = channel.lower()
    try:
        dchannel = dchannel.decode()
    except AttributeError:
        dchannel = channel.lower()
    chan = dchannel.replace('#', '')

    # time_data('serverid', '#channel', 'username', 'all-time')
    # checks for and removes expired time entries for username.
    if eff_name == 'all-time' and args == '':
        stringlist = 'bedazzled,soggy,gun_grease,silencer,sunglasses,accident_insurance,rain_coat,lucky_charm,duck_bomb,camping_permit,illegal_camping,camp_count,fatigue_point,fatigue'
        listitem = stringlist.split(',')
        for z in range(len(listitem)):

            # fatigue_point - reduces every hour by 10 points unless user is completed "fatigue" (see below)
            if listitem[z] == 'fatigue_point':
                utime = pc.gettok(duckinfo(server, dchannel, user, 'fatigue'), 1, '^')
                timem = pc.cputime() - float(utime)
                ftg_p = pc.gettok(duckinfo(server, dchannel, user, 'fatigue'), 0, '^')
                if ftg_p == '0':
                    continue
                # if fatigue time is greater than 6 hours, remove all fatigue
                if round(timem) > pc.hour6():
                    duckinfo(server, dchannel, user, 'fatigue', '0^' + str(pc.cputime()))
                    continue
                # if fatigue time is greater than 4 hours, deduct accordingly, 30 fatigue points
                if round(timem) >= pc.hour4():
                    if int(ftg_p) <= 30:
                        duckinfo(server, dchannel, user, 'fatigue', '0^' + str(pc.cputime()))
                    else:
                        math = int(ftg_p) - 30
                        duckinfo(server, dchannel, user, 'fatigue', str(math) + '^' + str(pc.cputime()))
                    continue
                # if fatigue time is greather than 1 hour, deduct accordingly, 10 fatigue points per hour
                if round(timem) >= pc.hour1():
                    if int(ftg_p) <= 10:
                        duckinfo(server, dchannel, user, 'fatigue', '0^' + str(pc.cputime()))
                    else:
                        ftg_p = int(ftg_p) - 10
                        duckinfo(server, dchannel, user, 'fatigue', str(ftg_p) + '^' + str(pc.cputime()))
                continue

            if pc.istok_n(rdata[server, chan][listitem[z]], user, ',', '^', 0) is True:
                tok = rdata[server, chan][listitem[z]].split(',')
                for x in range(len(tok)):
                    newtok = '0'
                    usrtok = pc.gettok(tok[x], 0, '^')
                    utime = pc.gettok(tok[x], 1, '^')

                    # ##################################################################################################
                    # rdata[server, chan]['duck_bomb'] = Username1^Bombs^Time,Username2^Bombs^Time,Username3^Bombs^Time,etc
                    # rdata[server, chan]['bombed'] = Username1,Username2,Username3,etc
                    if listitem[z] == 'duck_bomb':
                        utime = pc.gettok(tok[x], 2, '^')
                    # ##################################################################################################

                    if usrtok.lower() == user.lower():
                        timem = pc.cputime() - float(utime)

                        # player is fatigued and must rest timer
                        if listitem[z] == 'fatigue':
                            if round(timem) >= pc.hour2():
                                if pc.numtok(rdata[server, chan]['fatigue'], ',') < 2:
                                    newtok = '0'
                                else:
                                    newtok = pc.deltok(rdata[server, chan]['fatigue'], tok[x], ',')
                                pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'fatigue', newtok)
                                rdata[server, chan]['fatigue'] = newtok
                                duckinfo(server, dchannel, user, 'fatigue', '40^' + str(pc.cputime()))
                                break

                        # ##################################################################################################
                        # Illegal Camping 2 hour check - reinstate hunting permissions for illegal camping penalty after 2 hours
                        # username^time
                        if listitem[z] == 'illegal_camping':
                            # utime = pc.gettok(tok[x], 1, '^')
                            # timem = pc.cputime() - float(utime)
                            if round(timem) >= pc.hour2():
                                if pc.numtok(rdata[server, chan][listitem[z]], ',') < 2:
                                    newtok = '0'
                                else:
                                    newtok = pc.deltok(rdata[server, chan][listitem[z]], tok[x], ',')
                                pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, listitem[z], newtok)
                                rdata[server, chan][listitem[z]] = newtok
                                # pc.privmsg(server, channel, pc.gettok(tok[x], 0, '^') + ' > Hunting penalty for illegal camping has been lifted! \x034Make sure to buy a Camping Permit next time!\x03 \x033[Camp Grounds]\x03')
                                break
                        # Camping counter reset
                        # Camp counters are reset whenever the player's stored time has met the set rules time
                        # username^time^count
                        if listitem[z] == 'camp_count':
                            camping = pc.gettok(rdata[server, chan]['rules'], 6, ',')
                            camptimer = int(pc.gettok(camping, 1, '^')) * 3600
                            if round(timem) >= camptimer:
                                if pc.numtok(rdata[server, chan][listitem[z]], ',') < 2:
                                    newtok = '0'
                                else:
                                    newtok = pc.deltok(rdata[server, chan][listitem[z]], tok[x], ',')
                                pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, listitem[z], newtok)
                                rdata[server, chan][listitem[z]] = newtok
                                break
                        # ##################################################################################################

                        # 1 hour items ---------------------------------------------------------------------------------
                        if round(timem) >= pc.hour1() and eff_type(listitem[z]) == 1:
                            if pc.numtok(rdata[server, chan][listitem[z]], ',') < 2:
                                newtok = '0'
                            else:
                                newtok = pc.deltok(rdata[server, chan][listitem[z]], tok[x], ',')
                            pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, listitem[z], newtok)
                            rdata[server, chan][listitem[z]] = newtok
                            break
                        # 8 hour items ---------------------------------------------------------------------------------
                        elif round(timem) >= pc.hour8() and eff_type(listitem[z]) == 8:
                            if pc.numtok(rdata[server, chan][listitem[z]], ',') < 2:
                                newtok = '0'
                            else:
                                newtok = pc.deltok(rdata[server, chan][listitem[z]], tok[x], ',')
                            pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, listitem[z], newtok)
                            rdata[server, chan][listitem[z]] = newtok
                            break
                        # 24 hour items --------------------------------------------------------------------------------
                        elif round(timem) >= pc.hour24():
                            # 24 hour items
                            if eff_type(listitem[z]) == 2 or eff_type(listitem[z]) == 3:
                                if pc.numtok(rdata[server, chan][listitem[z]], ',') < 2:
                                    newtok = '0'
                                else:
                                    newtok = pc.deltok(rdata[server, chan][listitem[z]], tok[x], ',')
                                pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, listitem[z], newtok)
                                rdata[server, chan][listitem[z]] = newtok
                                break
                            # duck_bomb
                            if eff_type(listitem[z]) == 6:
                                if pc.numtok(rdata[server, chan][listitem[z]], ',') < 2:
                                    newtok = '0'
                                else:
                                    newtok = pc.deltok(rdata[server, chan][listitem[z]], tok[x], ',')
                                pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, listitem[z], newtok)
                                rdata[server, chan][listitem[z]] = newtok
                                break
                        else:
                            continue
                    else:
                        continue
            continue

    # time_data('serverid', '#channel', 'username', 'effect name', 'check')
    # checks specified effect for username
    if args == 'check':
        if pc.istok_n(rdata[server, chan][eff_name], user, ',', '^', 0) is True:
            tok = rdata[server, chan][eff_name].split(',')
            for x in range(len(tok)):
                usrtok = pc.gettok(tok[x], 0, '^')
                utime = pc.gettok(tok[x], 1, '^')
                newtok = '0'
                if usrtok.lower() == user.lower():
                    timem = pc.cputime() - float(utime)
                    if eff_type(eff_name) == 1 and timem >= pc.hour1():
                        if pc.numtok(rdata[server, chan][eff_name], ',') < 2:
                            newtok = '0'
                        else:
                            newtok = pc.deltok(rdata[server, chan][eff_name], tok[x], ',')
                        pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, eff_name, newtok)
                        rdata[server, chan][eff_name] = newtok
                        return
                    if eff_type(eff_name) == 2 and timem >= pc.hour24():
                        if pc.numtok(rdata[server, chan][eff_name], ',') < 2:
                            newtok = '0'
                        else:
                            newtok = pc.deltok(rdata[server, chan][eff_name], tok[x], ',')
                        pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, eff_name, newtok)
                        rdata[server, chan][eff_name] = newtok
                        return
                    if eff_type(eff_name) == 3 and timem >= pc.hour24():
                        if pc.numtok(rdata[server, chan][eff_name], ',') < 2:
                            newtok = '0'
                        else:
                            newtok = pc.deltok(rdata[server, chan][eff_name], tok[x], ',')
                        pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, eff_name, newtok)
                        rdata[server, chan][eff_name] = newtok
                    if eff_type(eff_name) >= 4:
                        return
                else:
                    continue
            return

    # time_data('serverid', '#channel', '0', 'effect name', 'clear', '0')
    # Clears the specified list
    if args == 'clear':
        rdata[server, chan][eff_name] = '0'
        pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, eff_name, '0')
        return

    # time_data('serverid', '#channel', 'username', 'effect name', 'add', <data='new data'>)
    # Adds data to rdata[server, chan][eff_name] and overwrites/updates previous existing data
    if args == 'add':
        if eff_type(eff_name) == 1 or eff_type(eff_name) == 2 or eff_type(eff_name) == 8:
            if rdata[server, chan][eff_name] != '0':
                rdata[server, chan][eff_name] = rdata[server, chan][eff_name] + ',' + user + '^' + str(pc.cputime())
            else:
                rdata[server, chan][eff_name] = user + '^' + str(pc.cputime())
            pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, eff_name, rdata[server, chan][eff_name])
            return

        if eff_type(eff_name) == 3:
            if rdata[server, chan][eff_name] != '0':
                rdata[server, chan][eff_name] = rdata[server, chan][eff_name] + ',' + user + '^' + str(pc.cputime()) + '^' + str(data)
            else:
                rdata[server, chan][eff_name] = user + '^' + str(pc.cputime()) + '^' + str(data)
            pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, eff_name, rdata[server, chan][eff_name])
            return

        if eff_type(eff_name) == 4:
            # # bombed permanent status!
            return 0

        if eff_type(eff_name) == 5:
            if rdata[server, chan][eff_name] != '0':
                rdata[server, chan][eff_name] = rdata[server, chan][eff_name] + ',' + user + '^' + str(data)
            else:
                rdata[server, chan][eff_name] = user + '^' + str(data)
            pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, eff_name, rdata[server, chan][eff_name])
            return

        if eff_type(eff_name) == 6:
            # duck_bomb
            # handled by ctrl_data
            return

        if eff_type(eff_name) == 7:
            # gun sabotage
            token = ''
            if rdata[server, chan][eff_name] != '0':
                token = rdata[server, chan][eff_name] + ',' + user
            if rdata[server, chan][eff_name] == '0':
                token = user
            pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, eff_name, token)
            rdata[server, chan][eff_name] = token
            return

    # time_data('serverid', '#channel', 'username', 'effect name', 'rem')
    # Removes player entry from effect
    if args == 'rem':
        if pc.numtok(rdata[server, chan][eff_name], ',') > 1:
            tokn = rdata[server, chan][eff_name].split(',')
            newt = '0'
            for x in range(len(tokn)):
                if pc.istok_n(tokn[x], user, ',', '^', '0') is True:
                    continue
                else:
                    if newt == '0':
                        newt = tokn[x]
                        continue
                    else:
                        newt = newt + ',' + tokn[x]
                        continue
            rdata[server, chan][eff_name] = newt
            pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, eff_name, rdata[server, chan][eff_name])
            return
        else:
            rdata[server, chan][eff_name] = '0'
            pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, eff_name, '0')
            return

# This is for time_data() to determine effect type.
def eff_type(eff_name):
    # Type 1 effect type (1 hour effect)
    if eff_name == 'bedazzled' or eff_name == 'soggy':
        return 1
    # Type 2 effect type (24 hour single effect)
    if eff_name == 'gun_grease' or eff_name == 'silencer' or eff_name == 'sunglasses' or eff_name == 'accident_insurance' or eff_name == 'rain_coat':
        return 2
    # Type 3 effect type (24 hour double effect)
    if eff_name == 'lucky_charm':
        return 3
    # Type 4 effect type (permanent time)
    if eff_name == 'bombed':
        return 4
    # Type 5 effect type (quantity effect)
    if eff_name == 'expl_ammo' or eff_name == 'popcorn' or eff_name == 'trigger_lock' or eff_name == 'bread_lock':
        return 5
    # Type 6 duck_bomb timer
    if eff_name == 'duck_bomb':
        return 6
    # Type 7 single use (for !shop 17 - sabotage)
    if eff_name == 'sabotage':
        return 7
    if eff_name == 'camping_permit':
        return 8

# Player stats and data handling =======================================================================================
# duckinfo('serverid', '#channel', 'username', <stat>, <data>)
# playername = Rounds?Mags?MaxRounds?MaxMags,Ducks,GoldenDucks,xp,level,levelup,notusedanymore,notusedanymore,Accuracy?Reliability?MaxReliability,BestTime,Accidents,Bread?MaxBread?Loaf?MaxLoaf,DuckFriends
# playername = Ammo,Ducks,GoldenDucks,xp,level,levelup,NOTUSED,NOTUSED,gunstats,besttime,accidents,bread,duckfriends
# Returns or changes specified user Duck stats
def duckinfo(server, channel, user, req, data=''):
    global rdata
    chan = str(channel.replace('#', '')).lower()
    userl = user
    sect = server + '_' + chan + '_ducks'
    # cnfdat = pc.cnfread(rdata[server, chan]['config_file'], sect, userl)
    cnfdat = rdata[server, chan]['users'][user]

    # Ammo rounds, maxrounds, mags, maxmags ----------------------------------------------------------------------------

    # Rounds - ammo is Rounds?MaxRounds?Mags?MaxMags -------------------------------------------------------------------
    # duckinfo('serverid', '#channel', 'username', 'ammo-r', <data=''>
    if req == 'ammo-r':
        ammo = pc.gettok(cnfdat, 0, ',')
        if data == '':
            return int(pc.gettok(ammo, 0, '?'))
        else:
            ammo = pc.reptok(ammo, 0, '?', str(data))
            newdat = pc.reptok(cnfdat, 0, ',', ammo)
            pc.cnfwrite(rdata[server, chan]['config_file'], sect, userl, newdat)
            rdata[server, chan]['users'][user] = newdat
            return 1

    # Max Rounds - ammo is Rounds?MaxRounds?Mags?MaxMags ---------------------------------------------------------------
    # duckinfo('serverid', '#channel', 'username', 'ammo-mr', <data=''>
    if req == 'ammo-mr':
        ammo = pc.gettok(cnfdat, 0, ',')
        if data == '':
            return int(pc.gettok(ammo, 2, '?'))
        else:
            ammo = pc.reptok(ammo, 2, '?', str(data))
            newdat = pc.reptok(cnfdat, 0, ',', ammo)
            pc.cnfwrite(rdata[server, chan]['config_file'], sect, userl, newdat)
            rdata[server, chan]['users'][user] = newdat
            return 1
    # Magazines - ammo is Rounds?MaxRounds?Mags?MaxMags ----------------------------------------------------------------
    # duckinfo('serverid', '#channel', 'username', 'ammo-m', <data=''>
    if req == 'ammo-m':
        ammo = pc.gettok(cnfdat, 0, ',')
        if data == '':
            return int(pc.gettok(ammo, 1, '?'))
        else:
            ammo = pc.reptok(ammo, 1, '?', str(data))
            newdat = pc.reptok(cnfdat, 0, ',', ammo)
            pc.cnfwrite(rdata[server, chan]['config_file'], sect, userl, newdat)
            rdata[server, chan]['users'][user] = newdat
            return 1
    # Max Magazines - ammo is Rounds?MaxRounds?Mags?MaxMags ------------------------------------------------------------
    # duckinfo('serverid', '#channel', 'username', 'ammo-mr', <data=''>
    if req == 'ammo-mm':
        ammo = pc.gettok(cnfdat, 0, ',')
        if data == '':
            return int(pc.gettok(ammo, 3, '?'))
        else:
            ammo = pc.reptok(ammo, 3, '?', str(data))
            newdat = pc.reptok(cnfdat, 0, ',', ammo)
            pc.cnfwrite(rdata[server, chan]['config_file'], sect, userl, newdat)
            rdata[server, chan]['users'][user] = newdat
            return 1

    # Bread bread, maxbread, load, maxloaf -----------------------------------------------------------------------------
    # bread is Bread?MaxBread?Loaf?MaxLoaf
    if req == 'bread-b':
        bread = pc.gettok(cnfdat, 11, ',')
        if data == '':
            return int(pc.gettok(bread, 0, '?'))
        else:
            bread = pc.reptok(bread, 0, '?', str(data))
            newdat = pc.reptok(cnfdat, 11, ',', bread)
            pc.cnfwrite(rdata[server, chan]['config_file'], sect, userl, newdat)
            rdata[server, chan]['users'][user] = newdat
            return 1
    if req == 'bread-mb':
        bread = pc.gettok(cnfdat, 11, ',')
        if data == '':
            return int(pc.gettok(bread, 1, '?'))
        else:
            bread = pc.reptok(bread, 1, '?', str(data))
            newdat = pc.reptok(cnfdat, 11, ',', bread)
            pc.cnfwrite(rdata[server, chan]['config_file'], sect, userl, newdat)
            rdata[server, chan]['users'][user] = newdat
            return 1
    if req == 'bread-l':
        bread = pc.gettok(cnfdat, 11, ',')
        if data == '':
            return int(pc.gettok(bread, 2, '?'))
        else:
            bread = pc.reptok(bread, 2, '?', str(data))
            newdat = pc.reptok(cnfdat, 11, ',', bread)
            pc.cnfwrite(rdata[server, chan]['config_file'], sect, userl, newdat)
            rdata[server, chan]['users'][user] = newdat
            return 1
    if req == 'bread-ml':
        bread = pc.gettok(cnfdat, 11, ',')
        if data == '':
            return int(pc.gettok(bread, 3, '?'))
        else:
            bread = pc.reptok(bread, 3, '?', str(data))
            newdat = pc.reptok(cnfdat, 11, ',', bread)
            pc.cnfwrite(rdata[server, chan]['config_file'], sect, userl, newdat)
            rdata[server, chan]['users'][user] = newdat
            return 1

    # Player stats info ------------------------------------------------------------------------------------------------
    if req == 'ducks':
        if data == '':
            return pc.gettok(cnfdat, 1, ',')
        else:
            duck_info = pc.reptok(cnfdat, 1, ',', str(str(data)))
            pc.cnfwrite(rdata[server, chan]['config_file'], sect, userl, duck_info)
            rdata[server, chan]['users'][user] = duck_info
            return 1
    if req == 'gducks':
        if data == '':
            return pc.gettok(cnfdat, 2, ',')
        else:
            duck_info = pc.reptok(cnfdat, 2, ',', str(data))
            pc.cnfwrite(rdata[server, chan]['config_file'], sect, userl, duck_info)
            rdata[server, chan]['users'][user] = duck_info
            return 1
    if req == 'xp':
        if data == '':
            return pc.gettok(cnfdat, 3, ',')
        else:
            duck_info = pc.reptok(cnfdat, 3, ',', str(str(data)))
            pc.cnfwrite(rdata[server, chan]['config_file'], sect, userl, duck_info)
            rdata[server, chan]['users'][user] = duck_info
            return 1
    if req == 'level':
        if data == '':
            return pc.gettok(cnfdat, 4, ',')
        else:
            duck_info = pc.reptok(cnfdat, 4, ',', str(data))
            pc.cnfwrite(rdata[server, chan]['config_file'], sect, userl, duck_info)
            rdata[server, chan]['users'][user] = duck_info
            return 1
    if req == 'levelup':
        if data == '':
            return pc.gettok(cnfdat, 5, ',')
        else:
            duck_info = pc.reptok(cnfdat, 5, ',', str(data))
            pc.cnfwrite(rdata[server, chan]['config_file'], sect, userl, duck_info)
            rdata[server, chan]['users'][user] = duck_info
            return 1
    if req == 'effects' or req == 'fatigue':  # NOT USED AS EFFECTS TO BE RE-ASSIGNED AS FATIGUE
        if data == '':
            return pc.gettok(cnfdat, 6, ',')
        else:
            duck_info = pc.reptok(cnfdat, 6, ',', str(data))
            pc.cnfwrite(rdata[server, chan]['config_file'], sect, userl, duck_info)
            rdata[server, chan]['users'][user] = duck_info
            return 1
    if req == 'inv':  # NOT USED TO BE RE-ASSIGNED
        if data == '':
            return pc.gettok(cnfdat, 7, ',')
        else:
            duck_info = pc.reptok(cnfdat, 7, ',', str(data))
            pc.cnfwrite(rdata[server, chan]['config_file'], sect, userl, duck_info)
            rdata[server, chan]['users'][user] = duck_info
            return 1
    # guninfo =
    if req == 'guninfo':
        if data == '':
            return pc.gettok(cnfdat, 8, ',')
        else:
            duck_info = pc.reptok(cnfdat, 8, ',', str(data))
            pc.cnfwrite(rdata[server, chan]['config_file'], sect, userl, duck_info)
            rdata[server, chan]['users'][user] = duck_info
            return 1
    if req == 'best':
        if data == '':
            return pc.gettok(cnfdat, 9, ',')
        else:
            duck_info = pc.reptok(cnfdat, 9, ',', str(data))
            pc.cnfwrite(rdata[server, chan]['config_file'], sect, userl, duck_info)
            rdata[server, chan]['users'][user] = duck_info
            return 1
    if req == 'accidents':
        if data == '':
            return pc.gettok(cnfdat, 10, ',')
        else:
            duck_info = pc.reptok(cnfdat, 10, ',', str(data))
            pc.cnfwrite(rdata[server, chan]['config_file'], sect, userl, duck_info)
            rdata[server, chan]['users'][user] = duck_info
            return 1
    if req == 'friend':
        if data == '':
            return pc.gettok(cnfdat, 12, ',')
        else:
            duck_info = pc.reptok(cnfdat, 12, ',', str(data))
            pc.cnfwrite(rdata[server, chan]['config_file'], sect, userl, duck_info)
            rdata[server, chan]['users'][user] = duck_info
            return 1
    return -1


# Inventory and effects (duckstats display) ============================================================================
# inveffect('serverid', '#channel', 'username')
# Returns a formatted string for use in !duckstats for inventory and effects display
def inveffect(server, channel, user):
    global rdata
    chan = str(channel.replace('#', '')).lower()
    huntingbag = '0'
    effects = '0'
    duser = user.decode()

    # check time data for user
    time_data(server, channel, duser, 'all-time')

    # gun grease
    if pc.istok_n(rdata[server, chan]['gun_grease'], duser, ',', '^', 0) is True:
        huntingbag = '\x037,1Gun Grease'

    # gun lock
    if pc.istok_n(rdata[server, chan]['trigger_lock'], duser, ',', '^', 0) is True:
        invuse = pc.gettok_n(rdata[server, chan]['trigger_lock'], duser, ',', '^', 0, 1)
        if huntingbag != '0':
            huntingbag = huntingbag + ' \x030,1|\x037,1 ' + 'Gun Lock \x034,1[' + str(invuse) + ']'
        if huntingbag == '0':
            huntingbag = '\x037,1Gun Lock\x034,1 [' + str(invuse) + ']'

    # silencer
    if pc.istok_n(rdata[server, chan]['silencer'], duser, ',', '^', 0) is True:
        if huntingbag != '0':
            huntingbag = huntingbag + ' \x030,1|\x037,1 ' + 'Silencer'
        if huntingbag == '0':
            huntingbag = '\x037,1Silencer'

    # lucky charm
    if pc.istok_n(rdata[server, chan]['lucky_charm'], duser, ',', '^', 0) is True:
        invuse = pc.gettok_n(rdata[server, chan]['lucky_charm'], duser, ',', '^', 0, 2)
        if huntingbag != '0':
            huntingbag = huntingbag + ' \x030,1|\x037,1 Lucky Charm \x034,1[+' + str(invuse) + 'xp]'
        if huntingbag == '0':
            huntingbag = '\x037,1Lucky Charm \x034,1[+' + str(invuse) + 'xp]'

    # sunglasses
    if pc.istok_n(rdata[server, chan]['sunglasses'], duser, ',', '^', 0) is True:
        if huntingbag != '0':
            huntingbag = huntingbag + ' \x030,1|\x037,1 ' + 'Sunglasses'
        if huntingbag == '0':
            huntingbag = '\x037,1Sunglasses'

    # accident insurance
    if pc.istok_n(rdata[server, chan]['accident_insurance'], duser, ',', '^', 0) is True:
        if huntingbag != '0':
            huntingbag = huntingbag + ' \x030,1|\x037,1 ' + 'Accident Insurance'
        if huntingbag == '0':
            huntingbag = '\x037,1Accident Insurance'

    # rain coat
    if pc.istok_n(rdata[server, chan]['rain_coat'], duser, ',', '^', 0) is True:
        if huntingbag != '0':
            huntingbag = huntingbag + ' \x030,1|\x037,1 ' + 'Rain Coat'
        if huntingbag == '0':
            huntingbag = '\x037,1Rain Coat'

    # bread lock
    if pc.istok_n(rdata[server, chan]['bread_lock'], duser, ',', '^', 0) is True:
        invuse = pc.gettok_n(rdata[server, chan]['bread_lock'], duser, ',', '^', 0, 1)
        if huntingbag != '0':
            huntingbag = huntingbag + ' \x030,1|\x037,1 Bread Box Lock \x034,1[' + str(invuse) + ']'
        if huntingbag == '0':
            huntingbag = '\x037,1Bread Box Lock \x034,1[' + str(invuse) + ']'

    # expl ammo
    if pc.istok_n(rdata[server, chan]['expl_ammo'], duser, ',', '^', 0) is True:
        invuse = pc.gettok_n(rdata[server, chan]['expl_ammo'], duser, ',', '^', 0, 1)
        if huntingbag != '0':
            huntingbag = huntingbag + ' \x030,1|\x037,1 Explosive Ammo \x034,1[' + str(invuse) + ']'
        if huntingbag == '0':
            huntingbag = '\x037,1Explosive Ammo \x034,1[' + str(invuse) + ']'

    # bag of popcorn
    if pc.istok_n(rdata[server, chan]['popcorn'], duser, ',', '^', 0):
        invuse = pc.gettok_n(rdata[server, chan]['popcorn'], duser, ',', '^', 0, 1)
        if huntingbag != '0':
            huntingbag = huntingbag + ' \x030,1|\x037,1 Bag of Popcorn \x034,1[' + str(invuse) + ']'
        if huntingbag == '0':
            huntingbag = '\x037,1Bag of Popcorn \x034,1[' + str(invuse) + ']'

    # camping permit
    if pc.istok_n(rdata[server, chan]['camping_permit'], duser, ',', '^', 0) is True:
        if huntingbag != '0':
            huntingbag = huntingbag + ' \x030,1|\x037,1 ' + 'Camping Permit'
        if huntingbag == '0':
            huntingbag = '\x037,1Camping Permit'

    # assemble hunting bag
    if huntingbag != '0':
        huntingbag = '\x038,1[HUNTING BAG] ' + huntingbag
    if huntingbag == '0':
        huntingbag = '\x038,1[HUNTING BAG]\x034,1 None'

    # fatigue
    if pc.istok_n(rdata[server, chan]['fatigue'], duser, ',', '^', 0) is True:
        if effects != '0':
            effects = effects + ' \x030,1|\x037,1 ' + 'Fatigued'
        if effects == '0':
            effects = '\x037,1Fatigued'

    # illegal camping
    if pc.istok_n(rdata[server, chan]['illegal_camping'], duser, ',', '^', 0) is True:
        if effects != '0':
            effects = effects + ' \x030,1|\x037,1 ' + 'Illegal Camping Penalty'
        if effects == '0':
            effects = '\x037,1Illegal Camping Penalty'

    # bedazzled
    if pc.istok_n(rdata[server, chan]['bedazzled'], duser, ',', '^', 0) is True:
        if effects != '0':
            effects = effects + ' \x030,1|\x037,1 ' + 'Bedazzled'
        if effects == '0':
            effects = '\x037,1Bedazzled'

    # soggy
    if pc.istok_n(rdata[server, chan]['soggy'], duser, ',', '^', 0) is True:
        if effects != '0':
            effects = effects + ' \x030,1|\x037,1 ' + 'Soggy'
        if effects == '0':
            effects = '\x037,1Soggy'

    # sabotaged
    if pc.istok_n(rdata[server, chan]['sabotage'], duser, ',', '^', 0) is True:
        if effects != '0':
            effects = effects + ' \x030,1|\x037,1 ' + 'Sabotage'
        if effects == '0':
            effects = '\x037,1Sabotage'

    # bombed
    if pc.istok_n(rdata[server, chan]['bombed'], duser, ',', '^', 0) is True:
        if effects != '0':
            effects = effects + ' \x030,1|\x037,1 Duck Bombed'
        if effects == '0':
            effects = '\x037,1Duck Bombed'

    # assemble effects box
    if effects != '0':
        effects = '\x038,1[EFFECTS] ' + effects
    if effects == '0':
        effects = '\x038,1[EFFECTS]\x034,1 None'
    # return formatted message
    return huntingbag + '::' + effects
# ===> inveffect

# duckstats function ===================================================================================================
def duckstats(server, channel, user, ruser, ext=''):
    global rdata
    dchannel = channel.decode()
    dchannel = dchannel.lower()
    duser = user.decode()
    try:
        druser = ruser.decode()
    except TypeError:
        druser = ruser
    chan = str(dchannel.replace('#', '')).lower()

    # prep stats
    time_data(server, dchannel, druser, 'all-time')

    rounds = str(duckinfo(server, dchannel, druser, 'ammo-r')).encode()
    mrounds = str(duckinfo(server, dchannel, druser, 'ammo-mr')).encode()
    mags = str(duckinfo(server, dchannel, druser, 'ammo-m')).encode()
    mmags = str(duckinfo(server, dchannel, druser, 'ammo-mm')).encode()

    bread = str(duckinfo(server, dchannel, druser, 'bread-b')).encode()
    mbread = str(duckinfo(server, dchannel, druser, 'bread-mb')).encode()
    loaf = str(duckinfo(server, dchannel, druser, 'bread-l')).encode()
    mloaf = str(duckinfo(server, dchannel, druser, 'bread-ml')).encode()

    tducks = str(duckinfo(server, dchannel, druser, 'ducks')).encode()
    gducks = str(duckinfo(server, dchannel, druser, 'gducks')).encode()
    xp = str(duckinfo(server, dchannel, druser, 'xp')).encode()
    level = str(duckinfo(server, dchannel, druser, 'level')).encode()
    accuracy = pc.gettok(duckinfo(server, dchannel, druser, 'guninfo'), 0, '?').encode()
    reliability = pc.gettok(duckinfo(server, dchannel, druser, 'guninfo'), 1, '?').encode()
    mreliability = pc.gettok(duckinfo(server, dchannel, druser, 'guninfo'), 2, '?').encode()
    besttime = duckinfo(server, dchannel, druser, 'best').encode()

    fatigue = str(duckinfo(server, dchannel, druser, 'fatigue'))
    fatigue = int(pc.gettok(fatigue, 0, '^'))
    if fatigue <= 50:
        fatigue = '\x033,1 ' + str(fatigue) + '%'
    elif 50 < fatigue <= 70:
        fatigue = '\x038,1 ' + str(fatigue) + '%'
    elif fatigue > 70:
        fatigue = '\x034,1 ' + str(fatigue) + '%'
    fatigue = fatigue.encode()

    camping = 'Camp Count: FREE'
    if game_rules(server, dchannel, 'camping') == 'on':
        if pc.istok_n(rdata[server, chan]['camping_permit'], druser, ',', '^', 0) is True:
            camping = 'Camp Count: HAS PERMIT'
        elif pc.istok_n(rdata[server, chan]['camping_permit'], druser, ',', '^', 0) is False:
            campc = '0'
            camprule = pc.gettok(rdata[server, chan]['rules'], 6, ',')
            tcamp = pc.gettok(camprule, 0, '^')
            if pc.istok_n(rdata[server, chan]['camp_count'], druser, ',', '^', 0) is True:
                campc = pc.gettok_n(rdata[server, chan]['camp_count'], druser, ',', '^', 0, 2)
            camping = 'Camp Count:\x034,1 ' + campc + '/' + tcamp
    camping = camping.encode()

    if besttime == b'0':
        besttime = b'NA'

    scorebox = ''
    gunbox = ''
    breadbox = ''

    if pc.istok(rdata[server, chan]['confiscated'], druser, ',') is True and game_rules(server, dchannel, 'gunconf') == 'on':
        gunstatus = b'Confiscated'
    elif pc.istok(rdata[server, chan]['jammed'], druser, ',') is True:
        gunstatus = b'Jammed'
    elif float(reliability) <= 65:
        gunstatus = b'Needs cleaning'
    else:
        gunstatus = b'OK'

    accidents = duckinfo(server, dchannel, druser, 'accidents').encode()
    friend = duckinfo(server, dchannel, druser, 'friend').encode()

    if game_rules(server, dchannel, 'infammo') == 'on':
        scorebox = b'\x037,1 Best Time:\x034,1 ' + besttime + b' \x030,1|\x037,1 Level:\x034,1 ' + level + b' \x030,1|\x037,1 xp:\x034,1 ' + xp + b' \x030,1|\x037,1 Fatigue:' + fatigue + b' \x030,1|\x037,1 Ducks:\x034,1 ' + tducks + b' \x030,1|\x037,1 Golden Ducks:\x034,1 ' + gducks + b' \x030,1|\x037,1 Befriended Ducks:\x034,1 ' + friend + b' \x030,1|\x037,1 Accidents:\x034,1 ' + accidents + b' \x030,1|\x037,1 ' + camping + b'\x03'
        breadbox = b'\x038,1[BREAD BOX]\x037,1 Bread Pieces:\x034,1 ' + bread + b'/' + mbread + b' \x030,1|\x037,1 Loaf: \x02\x033Inf\x02\x03'
        gunbox = b'\x038,1[GUN STATS]\x037,1 Status:\x034,1 ' + gunstatus + b' \x030,1|\x037,1 Rounds:\x034,1 ' + rounds + b'/' + mrounds + b' \x030,1|\x037,1 Magazines: \x02\x033Inf\x02\x03 \x030,1|\x037,1 Accuracy:\x034,1 ' + accuracy + b'% \x030,1|\x037,1 Current Reliability:\x034,1 ' + reliability + b'% \x030,1|\x037,1 Max Reliability:\x034,1 ' + mreliability + b'%\x03'
    if game_rules(server, dchannel, 'infammo') == 'off':
        scorebox = b'\x037,1 Best Time:\x034,1 ' + besttime + b' \x030,1|\x037,1 Level:\x034,1 ' + level + b' \x030,1|\x037,1 xp:\x034,1 ' + xp + b' \x030,1|\x037,1 Fatigue:' + fatigue + b' \x030,1|\x037,1 Ducks:\x034,1 ' + tducks + b' \x030,1|\x037,1 Golden Ducks:\x034,1 ' + gducks + b' \x030,1|\x037,1 Befriended Ducks:\x034,1 ' + friend + b' \x030,1|\x037,1 Accidents:\x034,1 ' + accidents + b' \x030,1|\x037,1 ' + camping + b'\x03'
        breadbox = b'\x038,1[BREAD BOX]\x037,1 Bread Pieces:\x034,1 ' + bread + b'/' + mbread + b' \x030,1|\x037,1 Loaf:\x034,1 ' + loaf + b'/' + mloaf
        gunbox = b'\x038,1[GUN STATS]\x037,1 Status:\x034,1 ' + gunstatus + b' \x030,1|\x037,1 Rounds:\x034,1 ' + rounds + b'/' + mrounds + b' \x030,1|\x037,1 Magazines:\x034,1 ' + mags + b'/' + mmags + b' \x030,1|\x037,1 Accuracy:\x034,1 ' + accuracy + b'% \x030,1|\x037,1 Current Reliability:\x034,1 ' + reliability + b'% \x030,1|\x037,1 Max Reliability:\x034,1 ' + mreliability + b'%\x03'
    # left off here need to finish porting inveffect
    hbe = inveffect(server, dchannel, ruser)
    huntingbag = pc.gettok(hbe, 0, '::')
    huntingbag = huntingbag.encode()
    effectsbox = pc.gettok(hbe, 1, '::')
    effectsbox = effectsbox.encode()

    # pc.notice_(server, user, b'\x038,1[DuckStats:\x037,1 ' + ruser + b'\x038,1] ' + scorebox + b' ' + gunbox)
    # pc.notice_(server, user, breadbox + b' ' + effectsbox)
    # pc.notice_(server, user, huntingbag)

    pc.notice_(server, user, b'\x038,1[DuckStats:\x037,1 ' + ruser + b'\x038,1] ' + scorebox)
    if game_rules(server, dchannel, 'bang') == 'on':
        pc.notice_(server, user, gunbox)
    if game_rules(server, dchannel, 'bef') == 'on':
        pc.notice_(server, user, breadbox)
    pc.notice_(server, user, effectsbox)
    pc.notice_(server, user, huntingbag)
    return


# Shop menu ============================================================================================================
# Builds specific menu and sends the shop menu to user
# ======================================================================================================================
def shopmenu(server, channel, user):
    global rdata
    dchannel = channel.decode()
    dchannel = dchannel.lower()
    # chan = dchannel.replace('#', '')
    # duser = str(user.decode()).lower()

    # ammo = bot.duckinfo(user, b'ammo')
    # rounds = bot.gettok(ammo, 0, '?')
    # mags = bot.gettok(ammo, 1, '?')
    # mrounds = bot.gettok(ammo, 2, '?')
    # mmags = bot.gettok(ammo, 3, '?')

    # single bullet
    shop1 = '1:\x037,1 Single Round\x034,1 (' + str(shopprice(server, channel, user, 1)) + ' xp)'
    if game_rules(server, dchannel, 'infammo') == 'on':
        shop1 = '1:\x0314,1 Single Round (' + str(shopprice(server, channel, user, 1)) + ' xp)'
    # refill magazine
    shop2 = '2:\x037,1 Refill Magazine\x034,1 (' + str(shopprice(server, channel, user, 2)) + ' xp)'
    if game_rules(server, dchannel, 'infammo') == 'on':
        shop2 = '2:\x0314,1 Refill Magazine (' + str(shopprice(server, channel, user, 2)) + ' xp)'
    # gun cleaning
    shop3 = '3:\x037,1 Gun Cleaning\x034,1 (' + str(shopprice(server, channel, user, 3)) + ' xp)'
    # explosive ammo
    shop4 = '4:\x037,1 Explosive Ammo\x034,1 (' + str(shopprice(server, channel, user, 4)) + ' xp)'
    # return confiscated gun
    shop5 = '5:\x037,1 Return Confiscated Gun\x034,1 (' + str(shopprice(server, channel, user, 5)) + ' xp)'
    if game_rules(server, dchannel, 'gunconf') == 'off':
        shop5 = '5:\x0314,1 Return Confiscated Gun (' + str(shopprice(server, channel, user, 5)) + ' xp)'
    # gun grease
    shop6 = '6:\x037,1 Gun Grease\x034,1 (' + str(shopprice(server, channel, user, 6)) + ' xp)'
    # gun upgrade
    shop7 = '7:\x037,1 Gun Upgrade\x034,1 (' + str(shopprice(server, channel, user, 7)) + ' xp)'
    # Gun Lock
    shop8 = '8:\x037,1 Gun Lock\x034,1 (' + str(shopprice(server, channel, user, 8)) + ' xp)'
    # silencer
    shop9 = '9:\x037,1 Silencer\x034,1 (' + str(shopprice(server, channel, user, 9)) + ' xp)'
    # lucky charm
    shop10 = '10:\x037,1 Lucky Charm\x034,1 (' + str(shopprice(server, channel, user, 10)) + ' xp)'
    # sunglasses
    shop11 = '11:\x037,1 Sunglasses\x034,1 (' + str(shopprice(server, channel, user, 11)) + ' xp)'
    # new clothes
    shop12 = '12:\x037,1 New Clothes\x034,1 (' + str(shopprice(server, channel, user, 12)) + ' xp)'
    # eye drops
    shop13 = '13:\x037,1 Eye Drops\x034,1 (' + str(shopprice(server, channel, user, 13)) + ' xp)'
    # mirror
    shop14 = '14:\x037,1 Mirror\x034,1 (' + str(shopprice(server, channel, user, 14)) + ' xp)'
    # handful of sand
    shop15 = '15:\x037,1 Handful of Sand\x034,1 (' + str(shopprice(server, channel, user, 15)) + ' xp)'
    # water bucket
    shop16 = '16:\x037,1 Water Bucket\x034,1 (' + str(shopprice(server, channel, user, 16)) + ' xp)'
    # sabotage
    shop17 = '17:\x037,1 Sabotage\x034,1 (' + str(shopprice(server, channel, user, 17)) + ' xp)'
    # accident insurance
    shop18 = '18:\x037,1 Accident Insurance\x034,1 (' + str(shopprice(server, channel, user, 18)) + ' xp)'
    if game_rules(server, dchannel, 'gunconf') == 'off':
        shop18 = '18:\x0314,1 Accident Insurance (' + str(shopprice(server, channel, user, 18)) + ' xp)'
    # loaf of bread
    shop19 = '19:\x037,1 Loaf of Bread\x034,1 (' + str(shopprice(server, channel, user, 19)) + ' xp)'
    if game_rules(server, dchannel, 'infammo') == 'on':
        shop19 = '19:\x0314,1 Loaf of Bread (' + str(shopprice(server, channel, user, 19)) + ' xp)'
    # bag of popcorn
    shop20 = '20:\x037,1 Bag of Popcorn\x034,1 (' + str(shopprice(server, channel, user, 20)) + ' xp)'
    # bread box lock
    shop21 = '21:\x037,1 Bread Box Lock\x034,1 (' + str(shopprice(server, channel, user, 21)) + ' xp)'
    # rain coat
    shop22 = '22:\x037,1 Rain Coat\x034,1 (' + str(shopprice(server, channel, user, 22)) + ' xp)'
    # magazine upgrade
    shop23 = '23:\x037,1 Magazine Upgrade\x034,1 (' + str(shopprice(server, channel, user, 23)) + ' xp)'
    # additional magazine
    shop24 = '24:\x037,1 Additional Magazine\x034,1 (' + str(shopprice(server, channel, user, 24)) + ' xp)'
    if game_rules(server, dchannel, 'infammo') == 'on':
        shop24 = '24:\x0314,1 Additional Magazine (' + str(shopprice(server, channel, user, 24)) + ' xp)'
    # camping permit
    shop25 = '25:\x037,1 Camping Permit\x034,1 (' + str(shopprice(server, channel, user, 25)) + ' xp)'
    # coffee
    shop26 = '26:\x037,1 Coffee\x034,1 (' + str(shopprice(server, channel, user, 26)) + ' xp)'

    # prepares menus
    # !bang off !bef on menu
    if game_rules(server, dchannel, 'bang') == 'off' and game_rules(server, dchannel, 'bef') == 'on':
        menu1 = '\x038,1[Shop Menu]\x034,1 ' + shop10 + ' \x037,1|\x034,1 ' + shop11 + ' \x037,1|\x034,1 ' + shop12 + ' \x037,1|\x034,1 ' + shop13 + ' \x037,1|\x034,1 ' + shop14 + ' \x037,1|\x034,1 ' + shop16 + ' \x037,1|\x034,1 ' + shop19
        menu2 = '\x038,1[Shop Menu]\x034,1 ' + shop20 + ' \x037,1|\x034,1 ' + shop21 + ' \x037,1|\x034,1 ' + shop22 + ' \x037,1|\x034,1 ' + shop25 + ' \x037,1|\x034,1 ' + shop26
        # if opt != '':
        #    irc.send(b'PRIVMSG ' + duckchan + b' :' + bytes(str(menu1), 'utf-8') + b'\r\n')
        #    irc.send(b'PRIVMSG ' + duckchan + b' :' + bytes(str(menu2), 'utf-8') + b'\r\n')
        #    irc.send(b'PRIVMSG ' + duckchan + b' :\x034,1Syntax:\x037,1 !shop \x037,1[\x037,1id\x037,1] [\x037,1target\x037,1]\r\n')
        #    return
        pc.notice_(server, user, menu1.encode())
        pc.notice_(server, user, menu2.encode())
        pc.notice_(server, user, '\x034,1Syntax:\x037,1 !shop \x037,1[\x037,1id\x037,1] [\x037,1target\x037,1]')
        return

    # !bang on !bef off menu
    elif game_rules(server, dchannel, 'bang') == 'on' and game_rules(server, dchannel, 'bef') == 'off':
        menu1 = '\x038,1[Shop Menu]\x034,1 ' + shop1 + ' \x037,1|\x034,1 ' + shop2 + ' \x037,1|\x034,1 ' + shop3 + ' \x037,1|\x034,1 ' + shop4 + ' \x037,1|\x034,1 ' + shop5 + ' \x037,1|\x034,1 ' + shop6 + ' \x037,1|\x034,1 ' + shop7 + ' \x037,1|\x034,1 ' + shop8 + ' \x037,1|\x034,1 ' + shop9 + ' \x037,1|\x034,1 ' + shop10
        menu2 = '\x038,1[Shop Menu]\x034,1 ' + shop11 + ' \x037,1|\x034,1 ' + shop12 + ' \x037,1|\x034,1 ' + shop13 + ' \x037,1|\x034,1 ' + shop14 + ' \x037,1|\x034,1 ' + shop15 + ' \x037,1|\x034,1 ' + shop16 + ' \x037,1|\x034,1 ' + shop17 + ' \x037,1|\x034,1 ' + shop18 + ' \x037,1|\x034,1 ' + shop22
        menu3 = '\x038,1[Shop Menu]\x034,1 ' + shop23 + ' \x037,1|\x034,1 ' + shop24 + ' \x037,1|\x034,1 ' + shop25 + ' \x037,1|\x034,1 ' + shop26
        # if opt != '':
        #    irc.send(b'PRIVMSG ' + duckchan + b' :' + bytes(str(menu1), 'utf-8') + b'\r\n')
        #    irc.send(b'PRIVMSG ' + duckchan + b' :' + bytes(str(menu2), 'utf-8') + b'\r\n')
        #    irc.send(b'PRIVMSG ' + duckchan + b' :' + bytes(str(menu3), 'utf-8') + b'\r\n')
        #    irc.send(b'PRIVMSG ' + duckchan + b' :\x034,1Syntax:\x037,1 !shop \x037,1[\x037,1id\x037,1] [\x037,1target\x037,1]\r\n')
        #    return
        pc.notice_(server, user, menu1.encode())
        pc.notice_(server, user, menu2.encode())
        pc.notice_(server, user, menu3.encode())
        pc.notice_(server, user, '\x034,1Syntax:\x037,1 !shop \x037,1[\x037,1id\x037,1] [\x037,1target\x037,1]')
        return

    # normal menu (!bang on, !bef on)
    elif game_rules(server, dchannel, 'bang') == 'on' and game_rules(server, dchannel, 'bef') == 'on':
        menu1 = '\x038,1[Shop Menu]\x034,1 ' + shop1 + ' \x037,1|\x034,1 ' + shop2 + ' \x037,1|\x034,1 ' + shop3 + ' \x037,1|\x034,1 ' + shop4 + ' \x037,1|\x034,1 ' + shop5 + ' \x037,1|\x034,1 ' + shop6 + ' \x037,1|\x034,1 ' + shop7 + ' \x037,1|\x034,1 ' + shop8 + ' \x037,1|\x034,1 ' + shop9 + ' \x037,1|\x034,1 ' + shop10
        menu2 = '\x038,1[Shop Menu]\x034,1 ' + shop11 + ' \x037,1|\x034,1 ' + shop12 + ' \x037,1|\x034,1 ' + shop13 + ' \x037,1|\x034,1 ' + shop14 + ' \x037,1|\x034,1 ' + shop15 + ' \x037,1|\x034,1 ' + shop16 + ' \x037,1|\x034,1 ' + shop17 + ' \x037,1|\x034,1 ' + shop18 + ' \x037,1|\x034,1 ' + shop19 + ' \x037,1|\x034,1 ' + shop20
        menu3 = '\x038,1[Shop Menu]\x034,1 ' + shop21 + ' \x037,1|\x034,1 ' + shop22 + ' \x037,1|\x034,1 ' + shop23 + ' \x037,1|\x034,1 ' + shop24 + ' \x037,1|\x034,1 ' + shop25 + ' \x037,1|\x034,1 ' + shop26
        # if opt != '':
        #    irc.send(b'PRIVMSG ' + duckchan + b' :' + bytes(str(menu1), 'utf-8') + b'\r\n')
        #    irc.send(b'PRIVMSG ' + duckchan + b' :' + bytes(str(menu2), 'utf-8') + b'\r\n')
        #    irc.send(b'PRIVMSG ' + duckchan + b' :' + bytes(str(menu3), 'utf-8') + b'\r\n')
        #    irc.send(b'PRIVMSG ' + duckchan + b' :\x034,1Syntax:\x037,1 !shop \x037,1[\x037,1id\x037,1] [\x037,1target\x037,1]\r\n')
        #    return
        pc.notice_(server, user, menu1.encode())
        pc.notice_(server, user, menu2.encode())
        pc.notice_(server, user, menu3.encode())
        pc.notice_(server, user, '\x034,1Syntax:\x037,1 !shop \x037,1[\x037,1id\x037,1] [\x037,1target\x037,1]')
        return

# shopprice ============================================================================================================
# Determines price of specified item. CHANGE YOUR PRICE VALUES HERE
# Item prices vary based on user stats, for !shop
def shopprice(server, channel, user, itemid):
    global rdata
    dchannel = channel.decode()
    dchannel = dchannel.lower()
    duser = user.decode()
    # duser = duser.lower()
    chan = dchannel.replace('#', '')

    # data prep
    mrounds = duckinfo(server, dchannel, duser, 'ammo-mr')
    mmags = duckinfo(server, dchannel, duser, 'ammo-mm')
    guninfo = duckinfo(server, dchannel, duser, 'guninfo')
    accuracy = pc.gettok(guninfo, 0, '?')
    mreliability = pc.gettok(guninfo, 2, '?')
    # 1 Extra Bullet ---------------------------------------------------------------------------------------------------
    if int(itemid) == 1:
        return 7
    # 2 Refill Magazine ------------------------------------------------------------------------------------------------
    if int(itemid) == 2:
        if int(mrounds) == 7:
            return 20
        if int(mrounds) == 8:
            return 25
        if int(mrounds) == 9:
            return 30
        if int(mrounds) == 10:
            return 35
        if int(mrounds) >= 11:
            return 40
    # 3 gun cleaning ---------------------------------------------------------------------------------------------------
    if int(itemid) == 3:
        if int(mreliability) <= 80:
            return 30
        if 80 < int(mreliability) < 85:
            return 35
        if 85 <= int(mreliability) < 90:
            return 40
        if 90 <= int(mreliability) < 95:
            return 45
        if 95 <= int(mreliability) <= 100:
            return 50
    # 4 explosive ammo -------------------------------------------------------------------------------------------------
    if int(itemid) == 4:
        return 35
    # 5 return confiscated gun -----------------------------------------------------------------------------------------
    if int(itemid) == 5:
        return 30
    # 6 gun grease -----------------------------------------------------------------------------------------------------
    if int(itemid) == 6:
        return 15
    # 7 gun uprade -----------------------------------------------------------------------------------------------------
    # Notes: change this for 2.0.0
    if int(itemid) == 7:
        if 90 < int(accuracy) < 100 <= int(mreliability):
            return 350
        elif int(accuracy) <= 75 and int(mreliability) <= 80:
            return 200
        elif int(accuracy) > 75 and int(mreliability) > 80:
            return 300
        else:
            return 250
    # 8 Gun Lock -------------------------------------------------------------------------------------------------------
    if int(itemid) == 8:
        if int(mrounds) == 7:
            return 25
        elif int(mrounds) == 8:
            return 30
        elif int(mrounds) == 9:
            return 35
        elif int(mrounds) == 10:
            return 40
        elif int(mrounds) == 11:
            return 45
        # if int(mrounds) >= 12:
        else:
            return 50
    # 9 silencer -------------------------------------------------------------------------------------------------------
    if int(itemid) == 9:
        return 20
    # 10 lucky charm ---------------------------------------------------------------------------------------------------
    if int(itemid) == 10:
        return 30
    # 11 sunglasses ----------------------------------------------------------------------------------------------------
    if int(itemid) == 11:
        return 20
    # 12 dry clothes ---------------------------------------------------------------------------------------------------
    if int(itemid) == 12:
        if duser not in rdata[server, chan]['soggy'] and duser not in rdata[server, chan]['bombed']:
            return 25
        if duser in rdata[server, chan]['soggy'] and duser not in rdata[server, chan]['bombed']:
            return 25
        if duser not in rdata[server, chan]['soggy'] and duser in rdata[server, chan]['bombed']:
            return 50
        if duser in rdata[server, chan]['soggy'] and duser in rdata[server, chan]['bombed']:
            return 75
    # 13 eye drops -----------------------------------------------------------------------------------------------------
    if int(itemid) == 13:
        return 35
    # 14 mirror --------------------------------------------------------------------------------------------------------
    if int(itemid) == 14:
        return 35
    # 15 handful of sand -----------------------------------------------------------------------------------------------
    if int(itemid) == 15:
        return 15
    # 16 water bucket --------------------------------------------------------------------------------------------------
    if int(itemid) == 16:
        return 20
    # 17 sabotage ------------------------------------------------------------------------------------------------------
    if int(itemid) == 17:
        return 15
    # 18 accident insurance --------------------------------------------------------------------------------------------
    if int(itemid) == 18:
        return 25
    # 19 loaf of bread -------------------------------------------------------------------------------------------------
    if int(itemid) == 19:
        return 30
    # 20 bag of popcorn ------------------------------------------------------------------------------------------------
    if int(itemid) == 20:
        return 40
    # 21 bread box lock ------------------------------------------------------------------------------------------------
    if int(itemid) == 21:
        return 35
    # 22 rain coat -----------------------------------------------------------------------------------------------------
    if int(itemid) == 22:
        return 30
    # 23 magazine upgrade ----------------------------------------------------------------------------------------------
    if int(itemid) == 23:
        if int(mrounds) == 7:
            return 40
        elif int(mrounds) == 8:
            return 45
        elif int(mrounds) == 9:
            return 50
        elif int(mrounds) == 10:
            return 55
        # if int(mrounds) >= 11:
        else:
            return 60
    # 24 additional magazine -------------------------------------------------------------------------------------------
    if int(itemid) == 24:
        if int(mmags) == 3:
            return 75
        if int(mmags) >= 4:
            return 100
    # 25 camping permit ------------------------------------------------------------------------------------------------
    if int(itemid) == 25:
        if pc.istok_n(rdata[server, chan]['illegal_camping'], duser, ',', '^', 0) is True:
            return 2000
        else:
            return 1000
    # 24 coffee --------------------------------------------------------------------------------------------------------
    if int(itemid) == 26:
        if pc.istok_n(rdata[server, chan]['fatigue'], duser, ',', '^', 0) is True:
            return 600
        else:
            return 300
    # unkown item/ID ---------------------------------------------------------------------------------------------------
    return 0

# shop =================================================================================================================
# controls the purchasing and interaction of the shop
def shop(server, channel, user, itemid, target=''):
    global rdata
    # dchannel = str(channel.decode()).lower()
    dchannel = channel.decode()
    dchannel = dchannel.lower()
    chan = dchannel.replace('#', '')
    # duser = str(user.decode()).lower()
    duser = user.decode()
    # duser = duser.lower()
    
    dtarget = ''
    if target != '':
        dtarget = target.decode()
        dtarget = pc.ul_case(server, channel, dtarget)
        # dtarget = dtarget.lower()

    # check for expired item entries in player inventory
    time_data(server, dchannel, duser, 'all-time')
    sect = server + '_' + chan
    dsect = server + '_' + chan + '_ducks'

    rounds = int(duckinfo(server, dchannel, duser, 'ammo-r'))
    mags = int(duckinfo(server, dchannel, duser, 'ammo-m'))
    mrounds = int(duckinfo(server, dchannel, duser, 'ammo-mr'))
    mmags = int(duckinfo(server, dchannel, duser, 'ammo-mm'))
    xp = int(duckinfo(server, dchannel, duser, 'xp'))
    gunstats = duckinfo(server, dchannel, duser, 'guninfo')
    accuracy = int(pc.gettok(gunstats, 0, '?'))
    reliability = float(pc.gettok(gunstats, 1, '?'))
    mreliability = int(pc.gettok(gunstats, 2, '?'))
    bread = int(duckinfo(server, dchannel, duser, 'bread-b'))
    mbread = int(duckinfo(server, dchannel, duser, 'bread-mb'))
    loaf = int(duckinfo(server, dchannel, duser, 'bread-l'))
    mloaf = int(duckinfo(server, dchannel, duser, 'bread-ml'))
    # fatigue = int(duckinfo(server, dchannel, duser, 'fatigue'))

    # not enough xp to purchase -----------------------------------------------------------------------------------
    if xp < shopprice(server, channel, user, int(itemid)):
        pc.notice_(server, user, 'You do not have enough xp for this purchase.')
        return
    # if a target is specified -------------------------------------------------------------------------------------
    if target != '':
        # targeted item checks ------------------------------------------------------------------------------------------
        if int(itemid) == 14 or int(itemid) == 15 or int(itemid) == 16 or int(itemid) == 17:
            if game_rules(server, dchannel, 'bang') == 'off':
                if int(itemid) == 15 or int(itemid) == 17:
                    pc.notice_(server, user, 'Based on current rules this item is not available.')
                    return
            # can't use it on yourself ---------------------------------------------------------------------------------
            if dtarget.lower() == duser.lower():
                pc.notice_(server, user, "Don't do that to yourself!")
                return
            # can't use it on the bot ----------------------------------------------------------------------------------
            if dtarget.lower() == rdata[server, 'botname'].lower():
                pc.notice_(server, user, 'Nice try ;-)')
                return
            # target not on channel -----------------------------------------------------------------------------------
            if pc.is_on_chan(server, channel, target) is False:
                pc.privmsg_(server, channel, target.decode() + ' is not in the channel.')
                return
            # target hasnt played yet ----------------------------------------------------------------------------------
            if pc.cnfexists(rdata[server, chan]['config_file'], dsect, dtarget) is False:
                pc.notice_(server, user, target.decode() + " hasn't played yet.")
                return

    # 1 - Single Bullet -----------------------------------------------------------------------------------------------
    if int(itemid) == 1:
        # rules disabled
        if game_rules(server, dchannel, 'infammo') == 'on' or game_rules(server, chan, 'bang') == 'off':
            pc.notice_(server, user, 'Based on current game rules, this item is not available.')
            return
        # mag is full
        if rounds == mrounds:
            pc.notice_(server, user, 'The current magazine is full.')
            return
        # shop purchase
        xp = int(xp) - shopprice(server, channel, user, 1)
        rounds += 1
        duckinfo(server, dchannel, duser, 'xp', str(xp))
        duckinfo(server, dchannel, duser, 'ammo-r', str(rounds))
        pc.notice_(server, user, 'You purchased a single bullet.')
        return
    # 2 - Refill Magazine -----------------------------------------------------------------------------------------
    if int(itemid) == 2:
        # rules disabled
        if game_rules(server, dchannel, 'infammo') == 'on' or game_rules(server, chan, 'bang') == 'off':
            pc.notice_(server, user, 'Based on current game rules, this item is not available.')
            return
        # already full
        if mags == mmags:
            pc.notice_(server, user, 'All your magazines are full.')
            return
        # purchase
        xp = int(xp) - shopprice(server, channel, user, 2)
        mags += 1
        duckinfo(server, dchannel, duser, 'xp', str(xp))
        duckinfo(server, dchannel, duser, 'ammo-m', str(mags))
        pc.notice_(server, user, 'You refilled 1 magazine.')
        return
    # 3 - Gun Cleaning --------------------------------------------------------------------------------------------
    if int(itemid) == 3:
        # rules disabled
        if game_rules(server, dchannel, 'bang') == 'off':
            pc.notice_(server, user, 'Based on current game rules, this item is not available.')
            return
        # don't need it
        if reliability == float(mreliability):
            pc.notice_(server, user, "Your gun doesn't need to be cleaned.")
            return
        # purchase
        xp = int(xp) - shopprice(server, channel, user, 3)
        reliability = mreliability
        gunstats = str(accuracy) + '?' + str(reliability) + '?' + str(mreliability)
        duckinfo(server, dchannel, duser, 'guninfo', gunstats)
        duckinfo(server, dchannel, duser, 'xp', str(xp))
        pc.notice_(server, user, 'Your gun is now cleaned and reliability is restored to maximum.')
        return
    # 4 - Explosive Ammo --------------------------------------------------------------------------------------------
    if int(itemid) == 4:
        # rules disabled
        if game_rules(server, dchannel, 'bang') == 'off':
            pc.notice_(server, user, 'Based on current game rules, this item is not available.')
            return
        # don't need it
        if pc.istok_n(rdata[server, chan]['expl_ammo'], duser, ',', '^', 0) is True:
            pc.notice_(server, user, 'You already own Explosive Ammo. [Rounds left: ' + str(pc.gettok_n(rdata[server, chan]['expl_ammo'], duser, ',', '^', 0, 1)) + ']')
            return
        # purchase
        xp = int(xp) - shopprice(server, channel, user, 4)
        duckinfo(server, dchannel, duser, 'xp', str(xp))
        time_data(server, dchannel, duser, 'expl_ammo', 'add', '50')
        pc.notice_(server, user, 'You bought 50 rounds of Explosive Ammo. Increased damage. These rounds are 15% more likely to hit their targets.')
        return
    # 5 - Return Confiscated Gun ---------------------------------------------------------------------------------------
    if int(itemid) == 5:
        # rules disabled
        if game_rules(server, dchannel, 'gunconf') == 'off' or game_rules(server, dchannel, 'bang') == 'off':
            pc.notice_(server, user, 'Based on current game rules, this item is not available.')
            return
        # don't need it
        # if duser not in rdata[server, chan]['confiscated']:
        if pc.iistok(rdata[server, chan]['confiscated'], duser, ',') is False:
            pc.notice_(server, user, 'Your gun is not currently confiscated.')
            return
        # purchase
        xp = int(xp) - shopprice(server, channel, user, 5)
        duckinfo(server, dchannel, duser, 'xp', str(xp))
        newtok = ''
        if rdata[server, chan]['confiscated'] == duser:
            newtok = '0'
        else:
            newtok = pc.deltok(rdata[server, chan]['confiscated'], duser, ',')
        pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'confiscated', newtok)
        rdata[server, chan]['confiscated'] = newtok
        pc.privmsg_(server, channel, '\x01ACTION returns ' + user.decode() + "'s gun.\x01")
        return
    # 6 - Gun Grease ---------------------------------------------------------------------------------------------------
    if int(itemid) == 6:
        # rules disabled
        if game_rules(server, dchannel, 'bang') == 'off':
            pc.notice_(server, user, 'Based on current game rules, this item is not available.')
            return
        # don't need it
        # if duser in rdata[server, chan]['gun_grease']:
        if pc.istok_n(rdata[server, chan]['gun_grease'], duser, ',', '^', 0) is True:
            # time math here
            ptime = pc.gettok_n(rdata[server, chan]['gun_grease'], duser, ',', '^', 0, 1)
            ptime = pc.cputime() - float(ptime)
            timeval = pc.timeconvert(ptime)
            pc.notice_(server, user, 'You already own Gun Grease. [Time Remaining: ' + str(timeval) + ']')
            return
        # purchase
        xp = int(xp) - shopprice(server, channel, user, 6)
        duckinfo(server, dchannel, duser, 'xp', str(xp))
        time_data(server, channel, duser, 'gun_grease', 'add')
        # rdata[server, chan]['gun_grease'][duser] = pc.cputime()
        pc.notice_(server, user, 'You purchased Gun Grease. Lower jamming odds and gun reliability will last longer for 24 hours.')
        return
    # 7 - Gun Upgrade ------------------------------------------------------------------------------------------------------
    if int(itemid) == 7:
        # rules disabled
        if game_rules(server, dchannel, 'bang') == 'off':
            pc.notice_(server, user, 'Based on current game rules, this item is not available.')
            return
        # don't need it
        if str(accuracy) == '100' and str(mreliability) == '100':
            pc.notice_(server, user, 'Your gun is already fully upgraded.')
            return
        # purchase
        xp = int(xp) - shopprice(server, channel, user, 7)
        duckinfo(server, dchannel, duser, 'xp', str(xp))
        if int(accuracy) < 100:
            accuracy = int(accuracy) + 5
        if int(mreliability) < 100:
            mreliability = int(mreliability) + 5
            reliability = mreliability
        gunstats = str(accuracy) + '?' + str(reliability) + '?' + str(mreliability)
        duckinfo(server, dchannel, duser, 'guninfo', gunstats)
        pc.notice_(server, user, 'You have upgraded your gun. Accuracy and reliability have increased.')
        return
    # 8 - Gun Lock -----------------------------------------------------------------------------------------------------
    if int(itemid) == 8:
        # rules disabled
        if game_rules(server, dchannel, 'bang') == 'off':
            pc.notice_(server, user, 'Based on current game rules, this item is not available.')
            return
        # dont need it
        # if duser in rdata[server, chan]['trigger_lock']:
        if pc.istok_n(rdata[server, chan]['trigger_lock'], duser, ',', '^', 0) is True:
            useleft = pc.gettok_n(rdata[server, chan]['trigger_lock'], duser, ',', '^', 0, 1)
            pc.notice_(server, user, 'You already own Gun Lock. [Remaining Use: ' + str(useleft) + ']')
            return
        # purchase
        xp = int(xp) - shopprice(server, channel, user, 8)
        duckinfo(server, dchannel, duser, 'xp', str(xp))
        # rdata[server, chan]['trigger_lock'][duser] = mrounds
        time_data(server, channel, duser, 'trigger_lock', 'add', str(mrounds))
        pc.notice_(server, user, 'You purchased Gun Lock. The gun will have a safety lock when no ducks are sighted for ' + str(mrounds) + ' uses.')
        return
    # 9 - Silencer ----------------------------------------------------------------------------------------------------
    if int(itemid) == 9:
        # rules disabled
        if game_rules(server, dchannel, 'bang') == 'off':
            pc.notice_(server, user, 'Based on current game rules, this item is not available.')
            return
        # dont need it
        # if duser in rdata[server, chan]['silencer']:
        if pc.istok_n(rdata[server, chan]['silencer'], duser, ',', '^', 0) is True:
            # time math here
            ptime = pc.gettok_n(rdata[server, chan]['silencer'], duser, ',', '^', 0, 1)
            ptime = pc.cputime() - float(ptime)
            timeval = pc.timeconvert(ptime)
            pc.notice_(server, user, 'You already own Silencer. [Time Remaining: ' + str(timeval) + ']')
            return
        # purchase
        xp = int(xp) - shopprice(server, channel, user, 8)
        duckinfo(server, dchannel, duser, 'xp', str(xp))
        # rdata[server, chan]['silencer'][duser] = pc.cputime()
        time_data(server, channel, duser, 'silencer', 'add')
        pc.notice_(server, user, 'You purchased a Silencer for your gun. You will not scare away ducks for 24 hours.')
        return
    # 10 - Lucky Charm -------------------------------------------------------------------------------------------------
    # v1.9.9 - changed from 3-10 random to 4-12 random.
    if int(itemid) == 10:
        # rules disabled - not sure why this was here
        # if game_rules(server, dchannel, 'bang') == 'off':
        #    pc.notice_(server, user, 'Based on current game rules, this item is not available.')
        #    return

        # already has lucky charm
        if pc.istok_n(rdata[server, chan]['lucky_charm'], duser, ',', '^', 0) is True:
            # time math here
            ptime = pc.gettok_n(rdata[server, chan]['lucky_charm'], duser, ',', '^', 0, 1)
            ptime = pc.cputime() - float(ptime)
            timeval = pc.timeconvert(ptime)
            pc.notice_(server, user, 'You already own Lucky Charm. [Time Remaining: ' + str(timeval) + ']')
            return
        # purchase
        xp = int(xp) - shopprice(server, channel, user, 10)
        duckinfo(server, dchannel, duser, 'xp', str(xp))
        lcxp = pc.rand(4, 12)
        time_data(server, channel, duser, 'lucky_charm', 'add', str(lcxp))
        pc.notice_(server, user, 'You purchased a Lucky Charm. You will earn an extra ' + str(lcxp) + ' xp for 24 hours.')
        return
    # 11 - sunglasses --------------------------------------------------------------------------------------------------
    if int(itemid) == 11:
        # dont need it
        if pc.istok_n(rdata[server, chan]['sunglasses'], duser, ',', '^', 0) is True:
            # time math here
            ptime = pc.gettok_n(rdata[server, chan]['sunglasses'], duser, ',', '^', 0, 1)
            ptime = pc.cputime() - float(ptime)
            timeval = pc.timeconvert(ptime)
            pc.notice_(server, user, 'You already own Sunglasses. [Time Remaining: ' + str(timeval) + ']')
            return
        # cannot buy sunglasses if currently bedazzled
        if pc.istok_n(rdata[server, chan]['bedazzled'], duser, ',', '^', 0) is True:
            # time math here
            # time math here
            ptime = pc.gettok_n(rdata[server, chan]['bedazzled'], duser, ',', '^', 0, 1)
            ptime = pc.cputime() - float(ptime)
            timeval = pc.timeconvert(ptime, 1)
            pc.notice_(server, user, 'You are currently bedazzled and have to wait for it to wear off to use Sunglasses. [Time Remaining: ' + str(timeval) + ']')
            return
        # purchase
        xp = int(xp) - shopprice(server, channel, user, 11)
        duckinfo(server, dchannel, duser, 'xp', str(xp))
        time_data(server, channel, duser, 'sunglasses', 'add')
        pc.notice_(server, user, 'You purchased Sunglasses. You are protected from bedazzlement for 24 hours.')
        return
    # 12 - dry clothes / new clothes -----------------------------------------------------------------------------------
    if int(itemid) == 12:
        # not soggy or bombed
        if pc.istok_n(rdata[server, chan]['soggy'], duser, ',', '^', 0) is False and pc.istok_n(rdata[server, chan]['bombed'], duser, ',', '^', 0) is False:
            pc.notice_(server, user, 'Your clothes are not wet or dirty.')
            return
        # purchase
        xp = int(xp) - shopprice(server, channel, user, 12)
        duckinfo(server, dchannel, duser, 'xp', str(xp))
        # remove soggy
        if pc.istok_n(rdata[server, chan]['soggy'], duser, ',', '^', '0') is True:
            time_data(server, channel, duser, 'soggy', 'rem')
        # remove bombed
        if pc.istok_n(rdata[server, chan]['bombed'], duser, ',', '^', '0') is True:
            time_data(server, channel, duser, 'bombed', 'rem')
        pc.notice_(server, user, 'You purchased New Clothes. You are no longer soggy and/or duck bombed.')
        return
    # 13 - eye drops ---------------------------------------------------------------------------------------------------
    if int(itemid) == 13:
        # not bedazzled
        if pc.istok_n(rdata[server, chan]['bedazzled'], duser, ',', '^', 0) is False:
            pc.notice_(server, user, 'You are not currently bedazzled.')
            return
        # purchase
        xp = int(xp) - shopprice(server, channel, user, 13)
        duckinfo(server, dchannel, duser, 'xp', str(xp))
        # remove bedazzled
        time_data(server, channel, duser, 'bedazzled', 'rem')
        pc.notice_(server, user, 'You purchased Eye Drops. You are no longer bedazzled.')
        return
    # 14 - mirror ------------------------------------------------------------------------------------------------------
    if int(itemid) == 14:
        # invalid stntax --!--
        if target == '':
            # ?? for now
            return
        # target already bedazzled
        if pc.istok_n(rdata[server, chan]['bedazzled'], dtarget, ',', '^', 0) is True:
            pc.privmsg_(server, channel, dtarget + ' is already bedazzled.')
            return
        # purchase
        xp = int(xp) - shopprice(server, channel, user, 14)
        duckinfo(server, dchannel, duser, 'xp', str(xp))
        # target wearing sunglasses!
        if pc.istok_n(rdata[server, chan]['sunglasses'], dtarget, ',', '^', 0) is True:
            pc.privmsg_(server, channel, user.decode() + ' > Bedazzles ' + dtarget + ', with a mirror, but ' + dtarget + ' is wearing sunglasses so the mirror has no effect.')
            return
        # target is bedazzled
        time_data(server, channel, dtarget, 'bedazzled', 'add')
        pc.privmsg_(server, channel, user.decode() + ' > Bedazzles ' + dtarget + ' with a mirror, who is now blinded for 1 hour.')
        return
    # 15 - handful of sand --------------------------------------------------------------------------------------
    if int(itemid) == 15:
        if target == '':
            # ?? for now
            return
        # rules disabled
        if game_rules(server, dchannel, 'bang') == 'off':
            pc.privmsg_(server, channel, 'Based on current game rules, this item is not available.')
            return
        # purchase
        xp = int(xp) - shopprice(server, channel, user, 15)
        duckinfo(server, dchannel, duser, 'xp', str(xp))
        # sand drops gun reliability by 5%
        # will change this soon to name it random 4-12%
        tacc = pc.gettok(duckinfo(server, dchannel, dtarget, 'guninfo'), 0, '?')
        trel = pc.gettok(duckinfo(server, dchannel, dtarget, 'guninfo'), 1, '?')
        tmrel = pc.gettok(duckinfo(server, dchannel, dtarget, 'guninfo'), 2, '?')
        if float(trel) < 5:
            trel = 0
        if float(trel) >= 5:
            trel = float(trel) - 5
        tgunstats = str(tacc) + '?' + str(trel) + '?' + str(tmrel)
        duckinfo(server, dchannel, dtarget, 'guninfo', tgunstats)
        pc.privmsg_(server, channel, user.decode() + ' > Pours a handful of sand into ' + dtarget + "'s gun, reducing its reliability by 5%.")
        return
    # 16 - water bucket -------------------------------------------------------------------------------------------
    if int(itemid) == 16:
        if target == '':
            # ?? For now
            return
        # target is already soggy
        if pc.istok_n(rdata[server, chan]['soggy'], dtarget, ',', '^', 0) is True:
            pc.privmsg_(server, channel, dtarget + ' is already soggy.')
            return
        # purchase
        xp = int(xp) - shopprice(server, channel, user, 16)
        duckinfo(server, dchannel, duser, 'xp', str(xp))
        # target has a rain coat
        if pc.istok_n(rdata[server, chan]['rain_coat'], dtarget, ',', '^', 0) is True:
            pc.privmsg_(server, channel, user.decode() + ' > Dumps a bucket of water on ' + dtarget + ', but thanks to a rain coat, ' + dtarget + ' is protected from being soggy.')
            return
        # target is soggy
        time_data(server, channel, dtarget, 'soggy', 'add')
        pc.privmsg_(server, channel, user.decode() + ' > Dumps a bucket of water on ' + dtarget + '. ' + dtarget + ' is now soggy for 1 hour.')
        return
    # 17 - sabotage ------------------------------------------------------------------------------------------
    if int(itemid) == 17:
        if target == '':
            # ?? For now
            return
        # rules disabled
        if game_rules(server, dchannel, 'bang') == 'off':
            pc.privmsg_(server, channel, 'Based on current game rules, this item is not available.')
            return
        # target is already sabotaged
        if pc.istok_n(rdata[server, chan]['sabotage'], dtarget, ',', '^', 0) is True:
            pc.privmsg_(server, channel, dtarget + "'s gun is already sabotaged.")
            return
        # purchase
        xp = int(xp) - shopprice(server, channel, user, 17)
        duckinfo(server, dchannel, duser, 'xp', str(xp))
        # target is sabotaged
        time_data(server, channel, dtarget, 'sabotage', 'add')
        pc.privmsg_(server, channel, user.decode() + ' > Sabotages the gun while ' + dtarget + " isn't looking.")
        return
    # 18 - accident insurance ------------------------------------------------------------------------------------
    if int(itemid) == 18:
        # rules disabled
        if game_rules(server, dchannel, 'bang') == 'off' or game_rules(server, dchannel, 'gunconf') == 'off':
            pc.notice_(server, user, 'Based on current game rules, this item is not available.')
            return
        # don't need it
        if pc.istok_n(rdata[server, chan]['accident_insurance'], duser, ',', '^', 0) is True:
            # time math here
            # time math here
            ptime = pc.gettok_n(rdata[server, chan]['accident_insurance'], duser, ',', '^', 0, 1)
            ptime = pc.cputime() - float(ptime)
            timeval = pc.timeconvert(ptime)
            pc.notice_(server, user, 'You already own Accident Insurance. [Time Remaining: ' + str(timeval) + ']')
            return
        # purchase
        xp = int(xp) - shopprice(server, channel, user, 18)
        duckinfo(server, dchannel, duser, 'xp', str(xp))
        # add insurance
        time_data(server, channel, duser, 'accident_insurance', 'add')
        pc.notice_(server, user, 'You purchased Accident Insurance. This will prevent gun confiscation for 24 hours.')
        return
    # 19 - bread 'ammo' for feeding ducks -------------------------------------------------------------------------
    if int(itemid) == 19:
        # rules disabled
        if game_rules(server, dchannel, 'infammo') == 'on' or game_rules(server, dchannel, 'bef') == 'off':
            pc.notice_(server, user, 'Based on current game rules, this item is not available.')
            return
        # bread box is full
        if int(loaf) == int(mloaf):
            pc.notice_(server, user, 'Your bread box is full.')
            return
        # purchase
        xp = int(xp) - shopprice(server, channel, user, 19)
        duckinfo(server, dchannel, duser, 'xp', str(xp))
        # get bread
        loaf = int(loaf) + 1
        duckinfo(server, dchannel, duser, 'bread-l', str(loaf))
        pc.notice_(server, user, 'You purchased 1 loaf of bread.')
        return
    # 20 - bag of popcorn -----------------------------------------------------------------------------------------
    if int(itemid) == 20:
        # rules disabled
        if game_rules(server, dchannel, 'bef') == 'off':
            pc.notice_(server, user, 'Based on current game rules, this item is not available.')
            return
        # dont need it
        if pc.istok_n(rdata[server, chan]['popcorn'], duser, ',', '^', 0) is True:
            useleft = pc.gettok_n(rdata[server, chan]['popcorn'], duser, ',', '^', 0, 1)
            pc.notice_(server, user, 'You already have a bag of popcorn. [Remaining pieces: ' + str(useleft) + ']')
            return
        # purchase
        xp = int(xp) - shopprice(server, channel, user, 20)
        duckinfo(server, dchannel, duser, 'xp', str(xp))
        # get popcorn
        time_data(server, dchannel, duser, 'popcorn', 'add', '50')
        pc.notice_(server, user, 'You purchased a Bag of Popcorn. You can now have better luck at befriending ducks for 50 pieces.')
        return
    # 21 - bread box lock ------------------------------------------------------------------------------------------
    if int(itemid) == 21:
        # rules disabled
        if game_rules(server, dchannel, 'bef') == 'off':
            pc.notice_(server, user, 'Based on current game rules, this item is not available.')
            return
        # already own this item
        if pc.istok_n(rdata[server, chan]['bread_lock'], duser, ',', '^', 0) is True:
            useleft = pc.gettok_n(rdata[server, chan]['bread_lock'], duser, ',', '^', 0, 1)
            pc.notice_(server, user, 'You already own Bread Box Lock. [Remaining uses: ' + str(useleft) + ']')
            return
        # purchase
        xp = int(xp) - shopprice(server, channel, user, 21)
        duckinfo(server, dchannel, duser, 'xp', str(xp))
        # get lock
        time_data(server, dchannel, duser, 'bread_lock', 'add', str(mbread))
        pc.notice_(server, user, 'You purchased Bread Box Lock. You can not toss bread when no ducks are around for ' + str(mbread) + ' uses.')
        return
    # 22 - rain coat -------------------------------------------------------------------------------------------------
    if int(itemid) == 22:
        # currently soggy
        if pc.istok_n(rdata[server, chan]['soggy'], duser, ',', '^', 0) is True:
            # time math here
            ptime = pc.gettok_n(rdata[server, chan]['soggy'], duser, ',', '^', 0, 1)
            ptime = pc.cputime() - float(ptime)
            timeval = pc.timeconvert(ptime, 1)
            pc.notice_(server, user, 'You are currently soggy and cannot purchase Rain Coat until you are dry. [Time Remaining: ' + str(timeval) + ']')
            return
        # don't need it
        if pc.istok_n(rdata[server, chan]['rain_coat'], duser, ',', '^', 0) is True:
            # time math here
            ptime = pc.gettok_n(rdata[server, chan]['rain_coat'], duser, ',', '^', 0, 1)
            ptime = pc.cputime() - float(ptime)
            timeval = pc.timeconvert(ptime)
            pc.notice_(server, user, 'You already own Rain Coat. [Time Remaining: ' + str(timeval) + ']')
            return
        # purchase
        xp = int(xp) - shopprice(server, channel, user, 22)
        duckinfo(server, dchannel, duser, 'xp', str(xp))
        # get rain coat
        time_data(server, dchannel, duser, 'rain_coat', 'add')
        pc.notice_(server, user, 'You purchased Rain Coat. This will protect against water buckets and duck bombs for 24 hours.')
        return
    # 23 - magazine upgrade ----------------------------------------------------------------------------------------
    if int(itemid) == 23:
        # rules disabled
        if game_rules(server, dchannel, 'bang') == 'off':
            pc.notice_(server, user, 'Based on current game rules, this item is not available.')
            return
        # no more upgradse
        if int(mrounds) == 12:
            pc.notice_(server, user, 'Your magazines are already fully upgraded, and cannot be upgraded further.')
            return
        # purchase
        xp = int(xp) - shopprice(server, channel, user, 23)
        duckinfo(server, dchannel, duser, 'xp', str(xp))
        # get upgrade
        mrounds = int(mrounds) + 1
        duckinfo(server, dchannel, duser, 'ammo-mr', str(mrounds))
        pc.notice_(server, user, 'You upgraded your magazines! They can now hold ' + str(mrounds) + ' rounds.')
        return
    # 24 - additional magazine -----------------------------------------------------------------------------------
    if int(itemid) == 24:
        # rules disabled
        if game_rules(server, dchannel, 'bang') == 'off':
            pc.notice_(server, user, 'Based on current game rules, this item is not available.')
            return
        # no more upgrade
        if int(mmags) == 5:
            pc.notice_(server, user, 'You cannot carry any more additional magazines.')
            return
        # purchase
        xp = int(xp) - shopprice(server, channel, user, 24)
        duckinfo(server, dchannel, duser, 'xp', str(xp))
        # get magazine
        mmags = int(mmags) + 1
        duckinfo(server, dchannel, duser, 'ammo-mm', str(mmags))
        pc.notice_(server, user, 'You purchased an additional magazine, you can now carry ' + str(mmags) + ' magazines.')
        return
    # 25 - camping permit ---------------------------------------------------------------------------------------------
    if int(itemid) == 25:
        # don't need it
        if pc.istok_n(rdata[server, chan]['camping_permit'], duser, ',', '^', 0) is True:
            # time math here
            ptime = pc.gettok_n(rdata[server, chan]['camping_permit'], duser, ',', '^', 0, 1)
            ptime = pc.cputime() - float(ptime)
            timeval = pc.timeconvert(ptime, 8)
            pc.notice_(server, user, 'You already own Camping Permit. [Time Remaining: ' + str(timeval) + ']')
            return
        # purchase
        xp = int(xp) - shopprice(server, channel, user, 25)
        duckinfo(server, dchannel, duser, 'xp', str(xp))
        # remove illegal camping restriction if applied (increased shop price paid)
        if pc.istok_n(rdata[server, chan]['illegal_camping'], duser, ',', '^', 0) is True:
            time_data(server, channel, duser, 'illegal_camping', 'rem')
        # add camping permit
        ctrl_data(server, dchannel, duser, 'camp_count', 'rem')
        time_data(server, channel, duser, 'camping_permit', 'add')
        pc.notice_(server, user, 'You purchased Camping Permit. This will allow you to camp out for 8 hours.')
        return
    # 26 - coffee -----------------------------------------------------------------------------------------------------
    if int(itemid) == 26:
        fatigue = duckinfo(server, dchannel, duser, 'fatigue')
        fatigue = int(pc.gettok(fatigue, 0, '^'))
        # don't need it
        if int(fatigue) == 0 and pc.istok_n(rdata[server, chan]['fatigue'], duser, ',', '^', 0) is False:
            pc.notice_(server, user, 'You currently do not need coffee.')
            return
        # purchase
        xp = int(xp) - shopprice(server, channel, user, 26)
        duckinfo(server, dchannel, duser, 'xp', str(xp))
        # remove fatigued status if applied
        if pc.istok_n(rdata[server, chan]['fatigue'], duser, ',', '^', 0) is True:
            tokx = pc.gettok_n(rdata[server, chan]['fatigue'], duser, ',', '^', 0, 1)
            if pc.numtok(rdata[server, chan]['fatigue'], ',') < 2:
                newtok = '0'
            else:
                newtok = pc.deltok(rdata[server, chan]['fatigue'], tokx, ',')
            pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'fatigue', newtok)
            rdata[server, chan]['fatigue'] = newtok
        # removes 50 fatigue points
        if int(fatigue) <= 50:
            fatigue = '0'
        else:
            fatigue = str(int(fatigue) - 50)
        duckinfo(server, dchannel, duser, 'fatigue', fatigue + '^' + str(pc.cputime()))
        pc.notice_(server, user, 'You purchased Coffee. Your fatigue has been reduced by up to 50%')
        return

    return

# ======================================================================================================================
# Swimming !swim
def swim(server, channel, user):
    global rdata
    dchannel = channel.decode()
    dchannel = dchannel.lower()
    chan = dchannel.replace('#', '')
    duser = user.decode()
    # duser = duser.lower()

    xp = duckinfo(server, dchannel, duser, 'xp')
    level = duckinfo(server, dchannel, duser, 'level')

    # check all timed items/effects
    time_data(server, dchannel, duser, 'all-time')

    # deterimine xp subtract
    rxp = 2
    if int(xp) >= 10000 or int(level) >= 10:
        rxp = 12
    elif 5000 <= int(xp) < 10000 and int(level) < 10:
        rxp = 8
    elif 5000 > int(xp) >= 1500:
        rxp = 4
    # deduct xp
    if int(rxp) >= int(xp):
        xp = 0
        duckinfo(server, dchannel, duser, 'xp', str(xp))
    if int(rxp) < int(xp):
        xp = int(xp) - int(rxp)
        duckinfo(server, dchannel, duser, 'xp', str(xp))
    # apply soggy
    if pc.istok_n(rdata[server, chan]['soggy'], duser, ',', '^', 0) is True:
        time_data(server, channel, duser, 'soggy', 'rem')
    time_data(server, channel, duser, 'soggy', 'add')
    # wash duck bomb off
    if pc.istok_n(rdata[server, chan]['bombed'], duser, ',', '^', 0) is True:
        time_data(server, channel, duser, 'bombed', 'rem')
        pc.privmsg_(server, channel, user.decode() + ' > \x0314*SPLASH*\x03     Jumps into the duck pond and rinses off the duck bombs, but ' + user.decode() + ' is now soggy for 1 hour.    \x034[-' + str(rxp) + ' xp]\x03')
        return
    # confirmation, player has raincoat
    if pc.istok_n(rdata[server, chan]['rain_coat'], duser, ',', '^', 0) is True:
        time_data(server, channel, duser, 'rain_coat', 'rem')
        pc.privmsg_(server, channel, user.decode() + ' > \x0314*SPLASH*\x03     Jumps into the duck pond and lost their rain coat. What are you doing? ' + user.decode() + ' is now soggy for 1 hour.    \x034[-' + str(rxp) + ' xp]\x03')
        return
    # confirmation
    pc.privmsg_(server, channel, user.decode() + ' > \x0314*SPLASH*\x03     Jumps into the duck pond. What are you doing? ' + user.decode() + ' is now soggy for 1 hour.    \x034[-' + str(rxp) + ' xp]\x03')
    return

# ======================================================================================================================
# Shooting guns

# !bang ----------------------------------------------------------------------------------------------------------------
def bang(server, channel, user):
    global rdata
    dchannel = channel.decode()
    dchannel = dchannel.lower()
    chan = dchannel.replace('#', '')
    duser = user.decode()
    # duser = duser.lower()
    lastexp = False  # For expl_ammo fix

    # new users with no stats
    # b'playername' = Rounds?Mags?MaxRounds?MaxMags,Ducks,GoldenDucks,xp,level,levelup,
    #                 fatigue,notusedanymore,Accuracy?Reliability?MaxReliability,BestTime,
    #                 Accidents,Bread?MaxBread,Loaf,MaxLoaf,DuckFriends
    if not pc.cnfexists(rdata[server, chan]['config_file'], server + '_' + chan + '_ducks', duser):
        dinfo = '7?3?7?3,0,0,0,1,200,0^' + str(pc.cputime()) + ',0,75?80?80,0,0,12?12?3?3,0'
        pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan + '_ducks', duser, str(dinfo))
        rdata[server, chan]['users'][duser] = str(dinfo)
        if pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan + '_ducks', 'cache') == '0':
            pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan + '_ducks', 'cache', '1')

    # gun is confiscated or player has disarm penalty
    if pc.iistok(rdata[server, chan]['confiscated'], duser, ',') is True or pc.iistok(rdata[server, chan]['disarmed'], duser, ',') is True:
        pc.privmsg_(server, channel, user.decode() + ' > \x034You are not armed.\x03')
        return

    # check all timed items/effects
    time_data(server, dchannel, duser, 'all-time')

    # player fatigued and must rest
    if pc.istok_n(rdata[server, chan]['fatigue'], duser, ',', '^', 0) is True and game_rules(server, dchannel, 'fatigue') == 'on':
        ptime = pc.gettok_n(rdata[server, chan]['fatigue'], duser, ',', '^', 0, 1)
        ptime = pc.hour2() - pc.ceiling(pc.cputime() - float(ptime))
        ptime = pc.hour24() - ptime
        timeval = pc.timeconvert(ptime)
        pc.privmsg_(server, channel, user.decode() + ' > \x034You are exhausted from fatigue! \x033[Time Remaining: ' + str(timeval) + ']\x03')
        return

    # player has illegal camping penalty
    if pc.istok_n(rdata[server, chan]['illegal_camping'], duser, ',', '^', 0) is True and game_rules(server, dchannel, 'camping') == 'on':
        ptime = pc.gettok_n(rdata[server, chan]['illegal_camping'], duser, ',', '^', 0, 1)
        ptime = pc.hour2() - pc.ceiling(pc.cputime() - float(ptime))
        ptime = pc.hour24() - ptime
        timeval = pc.timeconvert(ptime)
        pc.privmsg_(server, channel, user.decode() + ' > \x034You cannot hunt ducks because you have an illegal camping penalty. \x033[Time Remaining: ' + str(timeval) + ']\x03')
        return

    # player is soggy
    if pc.istok_n(rdata[server, chan]['soggy'], duser, ',', '^', 0) is True:
        # determine time remaining
        ptime = pc.gettok_n(rdata[server, chan]['soggy'], duser, ',', '^', 0, 1)
        ptime = pc.cputime() - float(ptime)
        timeval = pc.timeconvert(ptime, 1)
        pc.privmsg_(server, channel, user.decode() + " > \x034Your clothes are all soggy. You cannot hunt ducks until you're dry. \x033[Time Remaining: " + str(timeval) + ']\x03')
        return

    # player is bombed
    if pc.istok_n(rdata[server, chan]['bombed'], duser, ',', '^', 0) is True:
        pc.privmsg_(server, channel, user.decode() + " > \x034Your clothes are crusty and filthy from being duck bombed. You cannot hunt ducks like this, you need new clothes.")
        return

    # gun is sabotaged
    if pc.iistok(rdata[server, chan]['sabotage'], duser, ',') is True:
        if ducksdata(server, dchannel) > 0:
            time_data(server, channel, duser, 'sabotage', 'rem')
            pc.privmsg_(server, channel, user.decode() + ' > \x0314*CLICK PFFFFT*\x03     \x034Your gun was sabotaged.\x03')
            return
        elif ducksdata(server, dchannel) == 0 and pc.istok_n(rdata[server, chan]['trigger_lock'], duser, ',', '^', 0) is False:
            time_data(server, channel, duser, 'sabotage', 'rem')
            pc.privmsg_(server, channel, user.decode() + ' > \x0314*CLICK PFFFFT*\x03     \x034Your gun was sabotaged.\x03')
            return

    # shooting data
    # ammo = ''
    rounds = int(duckinfo(server, dchannel, duser, 'ammo-r'))
    mrounds = int(duckinfo(server, dchannel, duser, 'ammo-mr'))
    mags = int(duckinfo(server, dchannel, duser, 'ammo-m'))
    mmags = int(duckinfo(server, dchannel, duser, 'ammo-mm'))

    # gun data
    gunstats = duckinfo(server, dchannel, duser, 'guninfo')
    accuracy = int(pc.gettok(gunstats, 0, '?'))
    reliability = float(pc.gettok(gunstats, 1, '?'))
    mreliability = int(pc.gettok(gunstats, 2, '?'))
    # player data
    xp = duckinfo(server, dchannel, duser, 'xp')
    best = duckinfo(server, dchannel, duser, 'best')
    ducks = duckinfo(server, dchannel, duser, 'ducks')
    gducks = duckinfo(server, dchannel, duser, 'gducks')
    accidents = duckinfo(server, dchannel, duser, 'accidents')
    level = duckinfo(server, dchannel, duser, 'level')
    levelup = duckinfo(server, dchannel, duser, 'levelup')
    ftg_points = int(pc.gettok(duckinfo(server, dchannel, duser, 'fatigue'), 0, '^'))  # fatigue points
    # ftg_time = pc.gettok(duckinfo(server, dchannel, duser, 'fatigue'), 1, '^')  # fatigue timer

    # player gun needs service
    if float(reliability) <= 60:
        pc.privmsg_(server, channel, user.decode() + ' > \x0314*CLICK-CLACK*\x03     \x034Your gun is too dirty and needs to be cleaned...\x03')
        return

    # empty magazine
    if int(rounds) == 0:
        if game_rules(server, dchannel, 'infammo') == 'on':
            pc.privmsg_(server, channel, user.decode() + ' > \x0314*CLICK*\x03     \x034EMPTY MAGAZINE\x03 | Rounds:\x034 ' + str(rounds) + '\x03/' + str(mrounds) + ' | Magazines: \x02\x033Inf\x02\x03')
            return
        else:
            pc.privmsg_(server, channel, user.decode() + ' > \x0314*CLICK*\x03     \x034EMPTY MAGAZINE\x03 | Rounds:\x034 ' + str(rounds) + '\x03/' + str(mrounds) + ' | Magazines: ' + str(mags) + '/' + str(mmags))
            return

    # gun lock
    if pc.istok_n(rdata[server, chan]['trigger_lock'], duser, ',', '^', 0) is True and ducksdata(server, dchannel) == 0:
        useleft = pc.gettok_n(rdata[server, chan]['trigger_lock'], duser, ',', '^', 0, 1)
        if int(useleft) == 1:
            useleft = 0
            user_data(server, dchannel, duser, 'trigger_lock', 'rem')
        if int(useleft) > 1:
            useleft = int(useleft) - 1
            user_data(server, dchannel, duser, 'trigger_lock', 'edit', str(useleft))
        pc.privmsg_(server, channel, user.decode() + ' > \x0314*CLICK*\x03    \x034GUN LOCKED   [' + str(useleft) + ']\x03')
        return

    # gun jamming
    if pc.iistok(rdata[server, chan]['duck_jam'], duser, ',') is False or pc.iistok(rdata[server, chan]['jammed'], duser, ',') is True:
        jam = round(float(reliability))
        jammed = pc.rand(1, 100)

        if 70 >= int(jam) > 60:
            # user has gun grease
            if pc.istok_n(rdata[server, chan]['gun_grease'], duser, ',', '^', 0) is True:
                jam = jam + 13
                jammed = pc.rand(1, int(jam))
            # user does not have gun grease
            if pc.istok_n(rdata[server, chan]['gun_grease'], duser, ',', '^', 0) is False:
                jam = jam + 25
                jammed = pc.rand(1, int(jam))

        if jammed >= float(reliability) or pc.iistok(rdata[server, chan]['jammed'], duser, ',') is True:
            # add user to jammed list if list is empty
            if rdata[server, chan]['jammed'] == '0':
                rdata[server, chan]['jammed'] = duser
            # check for user, and add if not listed
            if pc.iistok(rdata[server, chan]['jammed'], duser, ',') is False:
                newdat = rdata[server, chan]['jammed'] + ',' + duser
                rdata[server, chan]['jammed'] = newdat
            pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'jammed', rdata[server, chan]['jammed'])
            pc.privmsg_(server, channel, user.decode() + ' > \x0314*CLACK*\x03     \x034Your gun is jammed, you must reload to unjam it...\x03')
            return

    # not jammed
    if pc.iistok(rdata[server, chan]['duck_jam'], duser, ',') is True:
        if pc.numtok(rdata[server, chan]['duck_jam'], ',') == 1:
            rdata[server, chan]['duck_jam'] = '0'
            pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'duck_jam', rdata[server, chan]['duck_jam'])
        else:
            token = rdata[server, chan]['duck_jam'].split(',')
            newstring = '0'
            for x in range(len(token)):
                if token[x] == duser:
                    continue
                if newstring == '0':
                    newstring = token[x]
                    continue
                if newstring != '0':
                    newstring = newstring + ',' + token[x]
                    continue
            rdata[server, chan]['duck_jam'] = newstring
            pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'duck_jam', rdata[server, chan]['duck_jam'])

    # fired a round
    rounds = int(rounds) - 1
    # ammo deduction
    duckinfo(server, dchannel, duser, 'ammo-r', str(rounds))

    # has expl ammo
    if pc.istok_n(rdata[server, chan]['expl_ammo'], duser, ',', '^', 0) is True:
        expammo = pc.gettok_n(rdata[server, chan]['expl_ammo'], duser, ',', '^', 0, 1)
        if int(expammo) == 1:
            # used up the last expl_ammo
            user_data(server, dchannel, duser, 'expl_ammo', 'rem')
            lastexp = True  # For expl_ammo fix
            reliability = float(reliability) - 0.03
        if int(expammo) > 1:
            # use 1 expl_ammo
            expammo = int(expammo) - 1
            user_data(server, dchannel, duser, 'expl_ammo', 'edit', str(expammo))
            # extra wear for ammo type
            reliability = float(reliability) - 0.03

    # reliability deduction
    # does not have gun_grease
    if pc.istok_n(rdata[server, chan]['gun_grease'], duser, ',', '^', 0) is False:
        reliability = float(reliability) - 0.1

    # has gun_grease
    if pc.istok_n(rdata[server, chan]['gun_grease'], duser, ',', '^', 0) is True:
        reliability = float(reliability) - 0.01

    reliability = round(reliability, 2)
    guninfo = str(accuracy) + '?' + str(reliability) + '?' + str(mreliability)
    duckinfo(server, dchannel, duser, 'guninfo', guninfo)

    # add 1 fatigue point per shot here
    if game_rules(server, dchannel, 'fatigue') == 'on':
        ftg_points = ftg_points + 1
        duckinfo(server, dchannel, duser, 'fatigue', str(ftg_points) + '^' + str(pc.cputime()))

    # a duck exists
    if ducksdata(server, dchannel) > 0:

        # duck fear management
        # user does not have silencer
        if pc.istok_n(rdata[server, chan]['silencer'], duser, ',', '^', 0) is False:
            if not rdata[server, chan]['fear_factor']:
                rdata[server, chan]['fear_factor'] = 0
            # scared the ducks away
            if rdata[server, chan]['fear_factor'] >= rdata[server, chan]['duckfear']:
                for x in range(len(rdata[server, chan]['duck'])):
                    if rdata[server, chan]['duck'][x] != '0':
                        rdata[server, chan]['duck'][x] = '0'  # Reset Duck ID data
                        rdata[server, chan]['golduckxp'][x] = '0'  # Reset golden duck XP variable (if applicable)
                    continue
                pc.privmsg_(server, channel, b"\x034Frightened by so much noise, all ducks in the area have fled.\x03     \x0314\xc2\xb7\xc2\xb0'`'\xc2\xb0-.,\xc2\xb8\xc2\xb8.\xc2\xb7\xc2\xb0'`")
                rdata[server, chan]['fear_factor'] = False
                rdata[server, chan]['gold_factor'] = False
                return
            # ducks are not scared
            if rdata[server, chan]['fear_factor'] < rdata[server, chan]['duckfear']:
                scare = pc.rand(2, 8)
                newdata = rdata[server, chan]['fear_factor'] + scare
                rdata[server, chan]['fear_factor'] = int(newdata)

        # fatigue check here (miss if fatigue is too high)
        # if ftg_points >= 90 and ftg_points <= 100:
        if game_rules(server, dchannel, 'fatigue') == 'on':
            if 80 <= ftg_points < 100:
                accuracy = accuracy - 50
                hitormiss = pc.rand(1, 170)
                # missed due to fatigue
                if hitormiss > int(accuracy):
                    # determine xp subtract
                    rxp = pc.rand(3, 8)
                    # deduct xp
                    if int(xp) <= rxp:
                        xp = 0
                    if int(xp) > rxp:
                        xp = int(xp) - rxp
                    duckinfo(server, dchannel, duser, 'xp', str(xp))
                    pc.privmsg_(server, channel, user.decode() + ' > \x0314*BANG*\x03     \x034MISSED due to fatigue   [-' + str(rxp) + ' xp]\x03')
                    return
            # player has collapsed from fatigue!
            if ftg_points >= 100:
                # determine xp subtract
                rxp = pc.rand(3, 8)
                # deduct xp
                if int(xp) <= rxp:
                    xp = 0
                if int(xp) > rxp:
                    xp = int(xp) - rxp
                duckinfo(server, dchannel, duser, 'xp', str(xp))
                if rdata[server, chan]['fatigue'] == '0':
                    rdata[server, chan]['fatigue'] = duser + '^' + str(pc.cputime())
                else:
                    rdata[server, chan]['fatigue'] = rdata[server, chan]['fatigue'] + ',' + duser + '^' + str(pc.cputime())
                pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'fatigue', rdata[server, chan]['fatigue'])
                pc.privmsg_(server, channel, user.decode() + ' > \x034has collapsed from fatigue and must rest for 2 hours!   [-' + str(rxp) + ' xp]\x03')
                return

        # check if player is bedazzled
        if pc.istok_n(rdata[server, chan]['bedazzled'], duser, ',', '^', 0) is True:
            # player is bedazzled
            accidents = int(accidents) + 1
            duckinfo(server, dchannel, duser, 'accidents', str(accidents))

            damage = ''
            dmg = pc.rand(1, 3)

            # determine xp subtract
            rxp = dmg
            if int(xp) >= 10000:
                rxp = dmg * 2
            if 5000 <= int(xp) < 10000:
                rxp = dmg + 3
            # if int(xp) < 5000 and int(xp) >= 1500:
            if 5000 > int(xp) >= 1500:
                rxp = dmg + 1

            # gunconf is off, extra -4 xp
            if game_rules(server, dchannel, 'gunconf') == 'off':
                rxp = rxp + 4

            if int(xp) <= rxp:
                xp = 0
            if int(xp) > rxp:
                xp = int(xp) - rxp
                duckinfo(server, dchannel, duser, 'xp', str(xp))

            # determine accident
            if dmg == 1:
                damage = 'Shot a distant window!'
            if dmg == 2:
                damage = 'Shot another hunter!'
            if dmg == 3:
                damage = 'Wildfire!'

            # bedazzled - gun confiscation is turned OFF
            if game_rules(server, dchannel, 'gunconf') == 'off':
                pc.privmsg_(server, channel, user.decode() + ' > \x0314*BANG*\x034     Missed due to being bedazzled. [-' + str(rxp) + ' xp] [' + str(damage) + ']\x03')
                return

            # bedazzled - gun confiscation is ON and player has accident insurance
            if pc.istok_n(rdata[server, chan]['accident_insurance'], duser, ',', '^', 0) is True:
                pc.privmsg_(server, channel, user.decode() + ' > \x0314*BANG*\x034     Missed due to being bedazzled. [-' + str(rxp) + ' xp] \x033[GUN NOT CONFISCATED: Accident Insurance]\x03')
                return
            # bedazzled - gun confiscation is ON and player DOES NOT have accident insurance
            if pc.istok_n(rdata[server, chan]['accident_insurance'], duser, ',', '^', 0) is False:
                if rdata[server, chan]['confiscated'] != '0':
                    newdata = rdata[server, chan]['confiscated'] + ',' + duser
                    rdata[server, chan]['confiscated'] = newdata
                if rdata[server, chan]['confiscated'] == '0':
                    rdata[server, chan]['confiscated'] = duser
                pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'confiscated', rdata[server, chan]['confiscated'])
                pc.privmsg_(server, channel, user.decode() + ' > \x0314*BANG*\x034     Missed due to being debazzled. [-' + str(rxp) + ' xp] [GUN CONFISCATED: ' + damage + ']\x03')
                return

        # determine duck
        duckdata = '0'
        duckid = ''
        duck_time = '0'
        for x in range(len(rdata[server, chan]['duck'])):
            if rdata[server, chan]['duck'][x] == '0':
                continue
            if rdata[server, chan]['duck'][x] != '0':
                duckdata = rdata[server, chan]['duck'][x]
                duckid = str(x)
                duck_time = pc.gettok(duckdata, 0, ',')
                break

        # determine hit or miss
        # hit or miss normal duck
        hitormiss = pc.rand(1, 100)

        # normal-gold duck
        if pc.gettok(duckdata, 1, ',') == 'gold':
            hitormiss = pc.rand(1, 200)

        # golden duck
        if pc.gettok(duckdata, 1, ',') == 'golden':
            hitormiss = pc.rand(1, 140)

        # expl ammo adds +15 accuracy
        if pc.istok_n(rdata[server, chan]['expl_ammo'], duser, ',', '^', 0) is True:
            hitormiss = hitormiss - 15

        # missed
        if hitormiss > int(accuracy):
            ricochet = pc.rand(1, 100)
            # missed shot ricochet
            if int(game_rules(server, dchannel, 'gunricochet')) > 0 and ricochet < int(game_rules(server, dchannel, 'gunricochet')):

                # accidents
                accidents = int(accidents) + 1
                duckinfo(server, dchannel, duser, 'accidents', str(accidents))

                # determine damage
                damage = ''
                dmg = pc.rand(1, 3)
                if dmg == 1:
                    damage = 'strikes a distant window!'
                if dmg == 2:
                    damage = 'strikes another hunter!'
                if dmg == 3:
                    damage = 'starts a wildfire!'

                # determine xp subtract
                rxp = dmg
                if int(xp) >= 10000:
                    rxp = dmg * 2
                # if int(xp) >= 5000 and int(xp) < 10000:
                if 5000 <= int(xp) < 10000:
                    rxp = dmg + 3
                # if int(xp) < 5000 and int(xp) >= 1500:
                if 5000 > int(xp) >= 1500:
                    rxp = dmg + 1

                # gunconf is off
                if game_rules(server, dchannel, 'gunconf') == 'off':
                    # deduct xp
                    rxp = rxp + 4
                    if int(xp) <= rxp:
                        xp = 0
                    if int(xp) > rxp:
                        xp = int(xp) - rxp
                    duckinfo(server, dchannel, duser, 'xp', str(xp))
                    pc.privmsg_(server, channel, user.decode() + ' > \x0314*BANG*    *PEEEWWWWW*\x03    The bullet ricochets and ' + str(damage) + ' \x034[-' + str(dmg) + ' xp] [Ricochet]\x03')
                    return

                # gun conf is ON, player has accident insurance
                if pc.istok_n(rdata[server, chan]['accident_insurance'], duser, ',', '^', 0) is True:
                    # deduct xp
                    rxp = rxp + 4
                    if int(xp) <= rxp:
                        xp = 0
                    if int(xp) > rxp:
                        xp = int(xp) - rxp
                    duckinfo(server, dchannel, duser, 'xp', str(xp))
                    pc.privmsg_(server, channel, user.decode() + ' > \x0314*BANG*    *PEEEWWWWW*\x03    The bullet ricochets and ' + damage + ' \x034[-' + str(dmg) + ' xp]\x03 \x033[GUN NOT CONFISCATED: Accident Insurance]\x03')
                    return

                # gun conf is ON, player does not have accident insurance
                if pc.istok_n(rdata[server, chan]['accident_insurance'], duser, ',', '^', 0) is False:
                    # deduct xp
                    if int(xp) <= rxp:
                        xp = 0
                    if int(xp) > rxp:
                        xp = int(xp) - rxp
                    duckinfo(server, dchannel, duser, 'xp', str(xp))
                    # gun confiscated
                    ctrl_data(server, dchannel, duser, 'confiscated', 'add')
                    pc.privmsg_(server, channel, user.decode() + ' > \x0314*BANG*    *PEEEWWWWW*\x03    The bullet ricochets and ' + damage + ' \x034[-' + str(dmg) + ' xp] [GUN CONFISCATED: Ricochet]\x03')
                    return

            # normal missed shot
            if pc.gettok(duckdata, 1, ',') == 'normal':
            # determine xp tier
                if int(xp) >= 10000 or int(level) >= 10:
                    rxp = 7
                # elif int(xp) >= 5000 and int(xp) < 10000 and int(level) < 10:
                elif 5000 <= int(xp) < 10000 and int(level) < 10:
                    rxp = 5
                # elif int(xp) < 5000 and int(xp) >= 1500:
                elif 5000 > int(xp) >= 1500:
                    rxp = 2
                else:
                    rxp = 1
                # deduct xp
                if int(xp) <= int(rxp):
                    xp = 0
                if int(xp) > int(rxp):
                    xp = int(xp) - int(rxp)
                duckinfo(server, dchannel, duser, 'xp', str(xp))
                pc.privmsg_(server, channel, user.decode() + ' > \x0314*BANG*\x03     \x034MISSED   [-' + str(rxp) + ' xp]\x03')
                return

            # normal-gold missed shot
            if pc.gettok(duckdata, 1, ',') == 'gold':
                # determine xp tier
                if int(xp) >= 10000 or int(level) >= 10:
                    rxp = 7
                # elif int(xp) >= 5000 and int(xp) < 10000 and int(level) < 10:
                elif 5000 <= int(xp) < 10000 and int(level) < 10:
                    rxp = 5
                # elif int(xp) < 5000 and int(xp) >= 1500:
                elif 5000 > int(xp) >= 1500:
                    rxp = 2
                else:
                    rxp = 1
                # deduct xp
                if int(xp) <= int(rxp):
                    xp = 0
                if int(xp) > int(rxp):
                    xp = int(xp) - int(rxp)
                duckinfo(server, dchannel, duser, 'xp', str(xp))

                # Add 1 point to variable xp multiplier
                varxp = int(rdata[server, chan]['golduckxp'][int(duckid)]) + 1
                rdata[server, chan]['golduckxp'][int(duckid)] = int(varxp)

                # first miss, not golden yet
                if pc.numtok(duckdata, ',') == 4:
                    duckdata = duckdata + ',1'
                    rdata[server, chan]['duck'][int(duckid)] = duckdata
                    pc.privmsg_(server, channel, user.decode() + ' > \x0314*BANG*\x03     \x034MISSED   [-' + str(rxp) + ' xp]\x03')
                    return

                # determine if duck will turn golden
                if pc.numtok(duckdata, ',') == 5 and pc.gettok(duckdata, 1, ',') == 'gold':
                    if int(pc.gettok(duckdata, 4, ',')) > 1:
                        duckstat = pc.rand(4, 7)
                        duckdata = pc.gettok(duckdata, 0, ',') + ',golden,' + str(duckstat) + ',' + pc.gettok(duckdata, 3, ',')
                        rdata[server, chan]['duck'][int(duckid)] = duckdata
                        pc.privmsg_(server, channel, user.decode() + ' > \x0314*BANG*\x03     \x034MISSED   [-' + str(rxp) + ' xp]\x037   \x02\\_O<    * GOLDEN DUCK DETECTED *\x02\x03')
                        return
                    if int(pc.gettok(duckdata, 4, ',')) <= 1:
                        duckstat = int(pc.gettok(duckdata, 4, ',')) + 1
                        duckdata = pc.gettok(duckdata, 0, ',') + ',' + pc.gettok(duckdata, 1, ',') + ',' + pc.gettok(duckdata, 2, ',') + ',' + pc.gettok(duckdata, 3, ',') + ',' + str(duckstat)
                        rdata[server, chan]['duck'][int(duckid)] = duckdata
                        pc.privmsg_(server, channel, user.decode() + ' > \x0314*BANG*\x03     \x034MISSED   [-' + str(rxp) + ' xp]\x03')
                        return

            # golden missed shot
            if pc.gettok(duckdata, 1, ',') == 'golden':
                # determine xp tier
                if int(xp) >= 10000 or int(level) >= 10:
                    rxp = 8
                elif int(xp) >= 5000 and int(xp) < 10000 and int(level) < 10:
                    rxp = 6
                elif int(xp) < 5000 and int(xp) >= 1500:
                    rxp = 4
                else:
                    rxp = 2
                # deduct xp
                if int(xp) <= int(rxp):
                    xp = 0
                if int(xp) > int(rxp):
                    xp = int(xp) - int(rxp)

                # Add 1 point to variable xp multiplier
                varxp = int(rdata[server, chan]['golduckxp'][int(duckid)]) + 1
                rdata[server, chan]['golduckxp'][int(duckid)] = int(varxp)

                duckinfo(server, dchannel, duser, 'xp', str(xp))
                pc.privmsg_(server, channel, user.decode() + ' > \x0314*BANG*\x03     \x034MISSED   [-' + str(rxp) + ' xp]\x03')
                return
        # hit
        if hitormiss <= int(accuracy):

            # normal ducks
            if pc.gettok(duckdata, 1, ',') == 'normal':

                # top stat counter add one shot
                t_stat(server, channel.decode(), 'add-bang')

                # player reaction time determination
                reacttime = round(pc.cputime() - float(duck_time), 2)
                if best == '0':
                    duckinfo(server, dchannel, duser, 'best', str(reacttime))
                    best = reacttime
                if float(best) > reacttime:
                    duckinfo(server, dchannel, duser, 'best', str(reacttime))
                # player duck count increase
                ducks = int(ducks) + 1
                duckinfo(server, dchannel, duser, 'ducks', str(ducks))
                # increase player xp - does not have lucky charm
                if pc.istok_n(rdata[server, chan]['lucky_charm'], duser, ',', '^', 0) is False:
                    exp = rdata[server, chan]['duckexp']
                    xp = int(xp) + exp
                    duckinfo(server, dchannel, duser, 'xp', str(xp))
                    pc.privmsg_(server, channel, user.decode() + ' > \x0314*BANG*\x03     you shot down the duck in ' + str(reacttime) + ' seconds.     \x02\\_X<\x02   \x0314*KWAK*\x03   \x033[+' + str(exp) + ' xp] [TOTAL DUCKS: ' + str(ducks) + ']\x03')
                # increase player xp - has lucky charm
                if pc.istok_n(rdata[server, chan]['lucky_charm'], duser, ',', '^', 0) is True:
                    lcxp = pc.gettok_n(rdata[server, chan]['lucky_charm'], duser, ',', '^', 0, 2)
                    exp = rdata[server, chan]['duckexp'] + int(lcxp)
                    xp = int(xp) + exp
                    duckinfo(server, dchannel, duser, 'xp', str(xp))
                    pc.privmsg_(server, channel, user.decode() + ' > \x0314*BANG*\x03     you shot down the duck in ' + str(reacttime) + ' seconds.     \x02\\_X<\x02   \x0314*KWAK*\x03   \x033[+' + str(exp) + ' xp - Lucky Charm] [TOTAL DUCKS: ' + str(ducks) + ']\x03')
                # reset duck info
                rdata[server, chan]['duck'][int(duckid)] = '0'
                rdata[server, chan]['golduckxp'][int(duckid)] = '0'
                rdata[server, chan]['timer'] = pc.cputime()
                # silently rearms all confiscated guns
                if game_rules(server, dchannel, 'gunconf') == 'on':
                    ctrl_data(server, dchannel, '0', 'confiscated', 'clear')
                # searching the bushes
                if int(game_rules(server, dchannel, 'thebushes')) > 0:
                    thebushes = game_rules(server, dchannel, 'thebushes')
                    searchbush = pc.rand(1, 100)
                    if int(searchbush) <= int(thebushes):
                        bushes = bush_search(server, dchannel, user.decode())
                        pc.privmsg_(server, channel, user.decode() + ' > ' + str(bushes))
                # check for level up
                if int(xp) >= int(levelup):
                    level_up(server, dchannel, user.decode())

                # camping counter (to determine illegal camping)
                if pc.istok_n(rdata[server, chan]['camping_permit'], duser, ',', '^', 0) is False and game_rules(server, dchannel, 'camping') == 'on':
                    # already has a camp count
                    if pc.istok_n(rdata[server, chan]['camp_count'], duser, ',', '^', 0) is True:
                        currentcount = pc.gettok_n(rdata[server, chan]['camp_count'], duser, ',', '^', 0, 2)
                        newcount = int(currentcount) + 1
                        ctrl_data(server, dchannel, duser, 'camp_count', 'edit', str(newcount))
                    # no camp count, set
                    else:
                        ctrl_data(server, dchannel, duser, 'camp_count', 'add')

                # check for illegal camping
                if pc.istok_n(rdata[server, chan]['camping_permit'], duser, ',', '^', 0) is False and game_rules(server, dchannel, 'camping') == 'on':
                    campcount = pc.gettok_n(rdata[server, chan]['camp_count'], duser, ',', '^', 0, 2)
                    camping = pc.gettok(rdata[server, chan]['rules'], 6, ',')
                    camptime = pc.gettok(camping, 1, '^')
                    campconfig = pc.gettok(camping, 0, '^')
                    # illegal camping!
                    if int(campcount) >= int(campconfig):
                        ctrl_data(server, dchannel, duser, 'camp_count', 'rem')
                        cctok = user.decode() + '^' + str(pc.cputime())
                        if rdata[server, chan]['illegal_camping'] == '0':
                            rdata[server, chan]['illegal_camping'] = cctok
                        else:
                            rdata[server, chan]['illegal_camping'] = rdata[server, chan]['illegal_camping'] + ',' + cctok
                        pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'illegal_camping', rdata[server, chan]['illegal_camping'])
                        pc.privmsg_(server, channel, user.decode() + ' > Has been penalized for illegal camping! ' + user.decode() + ' cannot hunt for 2 hours. \x034[Illegal Camping]')

                # add 2 fatigue points for normal duck
                if game_rules(server, dchannel, 'fatigue') == 'on':
                    ftg_points = ftg_points + 2
                    duckinfo(server, dchannel, duser, 'fatigue', str(ftg_points) + '^' + str(pc.cputime()))
                return

            # normal-gold ducks
            if pc.gettok(duckdata, 1, ',') == 'gold':
                # on first hit, turns golden (golden duck detected)
                ddmg = 1

                # has expl_ammo
                if pc.istok_n(rdata[server, chan]['expl_ammo'], duser, ',', '^', 0) is True or lastexp is True:
                    ddmg = 2

                duckhp = pc.gettok(duckdata, 2, ',')
                duckhp = int(duckhp) - int(ddmg)
                duckstat = pc.gettok(duckdata, 0, ',') + ',golden,' + str(duckhp) + ',' + pc.gettok(duckdata, 3, ',')
                rdata[server, chan]['duck'][int(duckid)] = duckstat
                # duckdata = duckstat

                pc.privmsg_(server, channel, user.decode() + ' > \x0314*BANG*\x03     The duck surivived!     \x02\x034\\_O< [Life -' + str(ddmg) + ']\x03\x02     \x02\x037* GOLDEN DUCK DETECTED *\x02\x03')
                return

            # golden ducks
            if pc.gettok(duckdata, 1, ',') == 'golden':
                
                duckhp = pc.gettok(duckdata, 2, ',')

                # duck survived - expl_ammo
                if pc.istok_n(rdata[server, chan]['expl_ammo'], duser, ',', '^', 0) is True or lastexp is True:
                    if int(duckhp) > 2:
                        ddmg = 2
                        duckhp = int(duckhp) - int(ddmg)
                        duckstat = pc.gettok(duckdata, 0, ',') + ',' + pc.gettok(duckdata, 1, ',') + ',' + str(duckhp) + ',' + pc.gettok(duckdata, 3, ',')
                        rdata[server, chan]['duck'][int(duckid)] = duckstat
                        duckdata = duckstat
                        pc.privmsg_(server, channel, user.decode() + ' > \x0314*BANG*\x03     The GOLDEN DUCK surivived!     \x02\x034\\_O< [Life -' + str(ddmg) + ']\x03\x02')
                        return

                # duck survived - regular ammo
                if pc.istok_n(rdata[server, chan]['expl_ammo'], duser, ',', '^', 0) is False and int(duckhp) > 1:
                    ddmg = 1
                    duckhp = int(duckhp) - int(ddmg)
                    duckstat = pc.gettok(duckdata, 0, ',') + ',' + pc.gettok(duckdata, 1, ',') + ',' + str(duckhp) + ',' + pc.gettok(duckdata, 3, ',')
                    rdata[server, chan]['duck'][int(duckid)] = duckstat
                    duckdata = duckstat
                    pc.privmsg_(server, channel, user.decode() + ' > \x0314*BANG*\x03     The GOLDEN DUCK surivived!     \x02\x034\\_O< [Life -' + str(ddmg) + ']\x03\x02')
                    return

                # shot down the golden duck
                expl = False
                if pc.istok_n(rdata[server, chan]['expl_ammo'], duser, ',', '^', 0) is True or lastexp is True:
                    if int(duckhp) <= 2:
                        expl = True

                if int(duckhp) == 1 or expl is True:

                    # top stat counter add one shot
                    t_stat(server, channel.decode(), 'add-bang')

                    if expl is True:
                        expl = False

                    # player reaction time determination
                    reacttime = round(pc.cputime() - float(duck_time), 2)
                    if best == '0':
                        duckinfo(server, dchannel, duser, 'best', str(reacttime))
                        best = reacttime
                    if float(best) > reacttime:
                        duckinfo(server, dchannel, duser, 'best', str(reacttime))
                    # increase golden ducks
                    gducks = int(gducks) + 1
                    duckinfo(server, dchannel, duser, 'gducks', str(gducks))
                    # increase xp
                    exp = int(rdata[server, chan]['duckexp']) * int(rdata[server, chan]['golduckxp'][int(duckid)])
                    # does not have lucky charm
                    if pc.istok_n(rdata[server, chan]['lucky_charm'], duser, ',', '^', 0) is False:
                        # exp = int(rdata[server, chan]['duckexp']) * 3
                        xp = int(xp) + exp
                        duckinfo(server, dchannel, duser, 'xp', str(xp))
                        pc.privmsg_(server, channel, user.decode() + ' > \x0314*BANG*\x03     you shot down the GOLDEN DUCK in ' + str(reacttime) + ' seconds.     \x02\\_X<\x02   \x0314*KWAK*\x03   \x033[+' + str(exp) + ' xp] [TOTAL GOLDEN DUCKS: ' + str(gducks) + ']\x03')
                    # increase xp has lucky charm
                    if pc.istok_n(rdata[server, chan]['lucky_charm'], duser, ',', '^', 0) is True:
                        # exp = int(rdata[server, chan]['duckexp']) * 3
                        lcxp = pc.gettok_n(rdata[server, chan]['lucky_charm'], duser, ',', '^', 0, 2)
                        exp = int(exp) + int(lcxp)
                        xp = int(xp) + int(exp)
                        duckinfo(server, dchannel, duser, 'xp', str(xp))
                        pc.privmsg_(server, channel, user.decode() + ' > \x0314*BANG*\x03     you shot down the GOLDEN DUCK in ' + str(reacttime) + ' seconds.     \x02\\_X<\x02   \x0314*KWAK*\x03   \x033[+' + str(exp) + ' xp - Lucky Charm] [TOTAL GOLDEN DUCKS: ' + str(gducks) + ']\x03')
                    # reset duck info
                    rdata[server, chan]['duck'][int(duckid)] = '0'
                    rdata[server, chan]['golduckxp'][int(duckid)] = '0'
                    rdata[server, chan]['timer'] = pc.cputime()
                    # silently rearms all confiscated guns
                    if game_rules(server, dchannel, 'gunconf') == 'on':
                        ctrl_data(server, dchannel, '0', 'confiscated', 'clear')
                    # searching the bushes
                    if int(game_rules(server, dchannel, 'thebushes')) > 0:
                        thebushes = game_rules(server, dchannel, 'thebushes')
                        searchbush = pc.rand(1, 100)
                        if int(searchbush) <= int(thebushes):
                            bushes = bush_search(server, dchannel, user.decode())
                            pc.privmsg_(server, channel, user.decode() + ' > ' + str(bushes))
                    # check for level up
                    if int(xp) >= int(levelup):
                        level_up(server, dchannel, user.decode())

                    # camping counter (to determine illegal camping)
                    if pc.istok_n(rdata[server, chan]['camping_permit'], duser, ',', '^', 0) is False and game_rules(server, dchannel, 'camping') == 'on':
                        # already has a camp count
                        if pc.istok_n(rdata[server, chan]['camp_count'], duser, ',', '^', 0) is True:
                            currentcount = pc.gettok_n(rdata[server, chan]['camp_count'], duser, ',', '^', 0, 2)
                            newcount = int(currentcount) + 1
                            ctrl_data(server, dchannel, duser, 'camp_count', 'edit', str(newcount))
                        # no camp count, set
                        else:
                            ctrl_data(server, dchannel, duser, 'camp_count', 'add')

                    # check for illegal camping
                    if pc.istok_n(rdata[server, chan]['camping_permit'], duser, ',', '^', 0) is False and game_rules(server, dchannel, 'camping') == 'on':
                        campcount = pc.gettok_n(rdata[server, chan]['camp_count'], duser, ',', '^', 0, 2)
                        camping = pc.gettok(rdata[server, chan]['rules'], 6, ',')
                        camptime = pc.gettok(camping, 1, '^')
                        campconfig = pc.gettok(camping, 0, '^')
                        # illegal camping!
                        if int(campcount) >= int(campconfig):
                            ctrl_data(server, dchannel, duser, 'camp_count', 'rem')
                            cctok = user.decode() + '^' + str(pc.cputime())
                            if rdata[server, chan]['illegal_camping'] == '0':
                                rdata[server, chan]['illegal_camping'] = cctok
                            else:
                                rdata[server, chan]['illegal_camping'] = rdata[server, chan]['illegal_camping'] + ',' + cctok
                            pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'illegal_camping', rdata[server, chan]['illegal_camping'])
                            pc.privmsg_(server, channel, user.decode() + ' > Has been penalized for illegal camping! ' + user.decode() + ' cannot hunt for 2 hours. \x034[Illegal Camping]')

                    # add 4 fatigue points for golden duck
                    if game_rules(server, dchannel, 'fatigue') == 'on':
                        ftg_points = ftg_points + 4
                        duckinfo(server, dchannel, duser, 'fatigue', str(ftg_points) + '^' + str(pc.cputime()))
                    return

    # missed - a duck does not exist
    if ducksdata(server, dchannel) == 0:

        accidents = int(accidents) + 1
        duckinfo(server, dchannel, duser, 'accidents', str(accidents))

        # ricochet
        ricochet = pc.rand(1, 100)
        if int(game_rules(server, dchannel, 'gunricochet')) > 0 and ricochet < int(game_rules(server, dchannel, 'gunricochet')):
            damage = ''
            dmg = pc.rand(1, 3)
            if dmg == 1:
                damage = 'strikes a distant window!'
            if dmg == 2:
                damage = 'strikes another hunter!'
            if dmg == 3:
                damage = 'starts a wildfire!'

            # determine xp subtract
            rxp = dmg
            if int(xp) >= 10000:
                rxp = dmg * 2
            if int(xp) >= 5000 and int(xp) < 10000:
                rxp = dmg + 3
            if int(xp) < 5000 and int(xp) >= 1500:
                rxp = dmg + 1

            # gunconf is off
            # if gunconf == 'off':
            if game_rules(server, dchannel, 'gunconf') == 'off':
                # deduct xp
                rxp = rxp + 4
                if int(xp) <= rxp:
                    xp = 0
                if int(xp) > rxp:
                    xp = int(xp) - rxp
                duckinfo(server, dchannel, duser, 'xp', str(xp))
                pc.privmsg_(server, channel, user.decode() + ' > \x0314*BANG*    *PEEEWWWWW*\x03    The bullet ricochets and ' + str(damage) + ' \x034[-' + str(dmg) + ' xp] [Ricochet]\x03')
                return

            # has accident insurance
            if pc.istok_n(rdata[server, chan]['accident_insurance'], duser, ',', '^', 0) is True:
                # deduct xp
                rxp = rxp + 4
                if int(xp) <= rxp:
                    xp = 0
                if int(xp) > rxp:
                    xp = int(xp) - rxp
                duckinfo(server, dchannel, duser, 'xp', str(xp))
                pc.privmsg_(server, channel, user.decode() + ' > \x0314*BANG*    *PEEEWWWWW*\x03    The bullet ricochets and ' + str(damage) + ' \x034[-' + str(rxp) + ' xp]\x03 \x033[GUN NOT CONFISCATED: Accident Insurance]\x03')
                return

            # does not have accident insurance
            if pc.istok_n(rdata[server, chan]['accident_insurance'], duser, ',', '^', 0) is False:
                # deduct xp
                if int(xp) <= rxp:
                    xp = 0
                if int(xp) > rxp:
                    xp = int(xp) - rxp
                duckinfo(server, dchannel, duser, 'xp', str(xp))
                # gun confiscated
                ctrl_data(server, dchannel, duser, 'confiscated', 'add')
                pc.privmsg_(server, channel, user.decode() + ' > \x0314*BANG*    *PEEEWWWWW*\x03    The bullet ricochets and ' + damage + ' \x034[-' + str(dmg) + ' xp] [GUN CONFISCATED: Ricochet]\x03')
                return

        # no ricochet
        else:

            damage = ''
            dmg = pc.rand(1, 3)
            if dmg == 1:
                damage = 'Shot a distant window!'
            if dmg == 2:
                damage = 'Shot another hunter!'
            if dmg == 3:
                damage = 'Wildfire!'

            # determine xp subtract
            rxp = dmg
            if int(xp) >= 10000:
                rxp = dmg * 2
            if int(xp) >= 5000 and int(xp) < 10000:
                rxp = dmg + 3
            if int(xp) < 5000 and int(xp) >= 1500:
                rxp = dmg + 1
            if int(xp) < 1500:
                rxp = dmg
            # gunconf is off
            if game_rules(server, dchannel, 'gunconf') == 'off':
                # deduct xp
                rxp = rxp + 4
                if int(xp) <= rxp:
                    xp = 0
                if int(xp) > rxp:
                    xp = int(xp) - rxp
                duckinfo(server, dchannel, duser, 'xp', str(xp))
                pc.privmsg_(server, channel, user.decode() + ' > \x0314*BANG*\x03    What did you shoot at? There is no duck in the area...   \x034[-' + str(rxp) + ' xp] [' + str(damage) + ']\x03')
                return

            # has accident insurance
            if pc.istok_n(rdata[server, chan]['accident_insurance'], duser, ',', '^', 0) is True:
                # deduct xp
                rxp = rxp + 4
                if int(xp) <= rxp:
                    xp = 0
                if int(xp) > rxp:
                    xp = int(xp) - rxp
                duckinfo(server, dchannel, duser, 'xp', str(xp))
                pc.privmsg_(server, channel, user.decode() + ' > \x0314*BANG*\x03    What did you shoot at? There is no duck in the area...    \x034[-' + str(rxp) + ' xp]\x03 \x033[GUN NOT CONFISCATED: Accident Insurance]\x03')
                return

            # does not have accident insurance
            if pc.istok_n(rdata[server, chan]['accident_insurance'], duser, ',', '^', 0) is False:
                # deduct xp
                if int(xp) <= rxp:
                    xp = 0
                if int(xp) > rxp:
                    xp = int(xp) - rxp
                duckinfo(server, dchannel, duser, 'xp', str(xp))
                # gun confiscation
                ctrl_data(server, dchannel, duser, 'confiscated', 'add')
                pc.privmsg_(server, channel, user.decode() + ' > \x0314*BANG*\x03    What did you shoot at? There is no duck in the area...   \x034[-' + str(rxp) + ' xp] [GUN CONFISCATED: ' + str(damage) + ']\x03')
                return
        # pc.privmsg_(server, channel, user.decode() + ' > Missed!')
        return

# !reload --------------------------------------------------------------------------------------------------------------
def reload(server, channel, user):
    global rdata
    dchannel = channel.decode()
    dchannel = dchannel.lower()
    chan = dchannel.replace('#', '')
    duser = user.decode()
    # duser = duser.lower()

    # new users with no stats
    if pc.cnfexists(rdata[server, chan]['config_file'], server + '_' + chan + '_ducks', duser) is False:
        if game_rules(server, dchannel, 'infammo') == 'on':
            pc.privmsg_(server, channel, user.decode() + " > Your gun doesn't need to be reloaded. | Rounds: 7/7 | Magazines: \x02\x033Inf\x02\x03")
            return
        if game_rules(server, dchannel, 'infammo') == 'off':
            pc.privmsg_(server, channel, user.decode() + " > Your gun doesn't need to be reloaded. | Rounds: 7/7 | Magazines: 3/3")
            return
        return

    # check all timed items/effects
    time_data(server, dchannel, duser, 'all-time')

    rounds = int(duckinfo(server, dchannel, duser, 'ammo-r'))
    mrounds = int(duckinfo(server, dchannel, duser, 'ammo-mr'))
    mags = int(duckinfo(server, dchannel, duser, 'ammo-m'))
    mmags = int(duckinfo(server, dchannel, duser, 'ammo-mm'))

    # check if player has illegal camping restriction
    if pc.istok_n(rdata[server, chan]['illegal_camping'], duser, ',', '^', 0) is True and game_rules(server, dchannel, 'camping') == 'on':
        ptime = pc.gettok_n(rdata[server, chan]['illegal_camping'], duser, ',', '^', 0, 1)
        ptime = pc.hour2() - pc.ceiling(pc.cputime() - float(ptime))
        ptime = pc.hour24() - ptime
        timeval = pc.timeconvert(ptime)
        pc.privmsg_(server, channel, user.decode() + ' > \x034You currently have an illegal camping penalty. \x033[Time Remaining: ' + str(timeval) + ']\x03')
        return

    # check if player's gun is confiscated
    if game_rules(server, dchannel, 'gunconf') == 'on' and pc.istok(rdata[server, chan]['confiscated'], duser, ',') is True:
        pc.privmsg_(server, channel, user.decode() + ' > \x034You are not armed.\x03')
        return

    # check if player is exhustted from fatigue
    if pc.istok_n(rdata[server, chan]['fatigue'], duser, ',', '^', 0) is True:
        ptime = pc.gettok_n(rdata[server, chan]['fatigue'], duser, ',', '^', 0, 1)
        ptime = pc.hour2() - pc.ceiling(pc.cputime() - float(ptime))
        ptime = pc.hour24() - ptime
        timeval = pc.timeconvert(ptime)
        pc.privmsg_(server, channel, user.decode() + ' > \x034You are exhausted from fatigue! \x033[Time Remaining: ' + str(timeval) + ']\x03')
        return

    # Unjam gun
    if pc.istok(rdata[server, chan]['jammed'], duser, ',') is True:
        ctrl_data(server, dchannel, duser, 'jammed', 'rem')
        ctrl_data(server, dchannel, duser, 'duck_jam', 'add')
        pc.privmsg_(server, channel, user.decode() + ' > \x0314*Crr..CLICK*\x03     You unjam your gun.')
        return

    # reloading gun
    if int(rounds) == 0:

        # out of magazines
        if int(mags) == 0 and game_rules(server, dchannel, 'infammo') == 'off':
            pc.privmsg_(server, channel, user.decode() + " > \x034You are out of magazines.\x03 | Rounds:\x034 0\x03/" + str(mrounds) + " | Magazines:\x034 0\x03/" + str(mmags))
            return

        # successful reload
        if game_rules(server, dchannel, 'infammo') == 'off':
            mags = int(mags) - 1
        rounds = mrounds
        duckinfo(server, dchannel, duser, 'ammo-r', str(rounds))
        duckinfo(server, dchannel, duser, 'ammo-m', str(mags))
        if game_rules(server, dchannel, 'infammo') == 'on':
            pc.privmsg_(server, channel, user.decode() + " > \x0314*CLACK CLACK*\x03     You reload. | Rounds: " + str(rounds) + '/' + str(mrounds) + ' | Magazines: \x02\x033Inf\x02\x03')
        if game_rules(server, dchannel, 'infammo') == 'off':
            pc.privmsg_(server, channel, user.decode() + " > \x0314*CLACK CLACK*\x03     You reload. | Rounds: " + str(rounds) + '/' + str(mrounds) + ' | Magazines: ' + str(mags) + '/' + str(mmags))
        return

    # gun doesn't need to be reloaded
    if int(rounds) != 0:
        if game_rules(server, dchannel, 'infammo') == 'on':
            pc.privmsg_(server, channel, user.decode() + " > Your gun doesn't need to be reloaded. | Rounds: " + str(rounds) + '/' + str(mrounds) + ' | Magazines: \x02\x033Inf\x02\x03')
        if game_rules(server, dchannel, 'infammo') == 'off':
            pc.privmsg_(server, channel, user.decode() + " > Your gun doesn't need to be reloaded. | Rounds: " + str(rounds) + '/' + str(mrounds) + ' | Magazines: ' + str(mags) + '/' + str(mmags))
        return

# ======================================================================================================================
# Feeding ducks (!bef)

# ----------------------------------------------------------------------------------------------------------------------
# !bef function
def bef(server, channel, user):
    global rdata
    dchannel = channel.decode()
    dchannel = dchannel.lower()
    chan = dchannel.replace('#', '')
    duser = user.decode()
    # duser = duser.lower()
    popped = False  # For popcorn fix

    # new users with no stats
    # b'playername' = Rounds?Mags?MaxRounds?MaxMags,Ducks,GoldenDucks,xp,level,levelup,
    #                 notusedanymore,notusedanymore,Accuracy?Reliability?MaxReliability,BestTime,
    #                 Accidents,Bread?MaxBread,Loaf,MaxLoaf,DuckFriends
    if not pc.cnfexists(rdata[server, chan]['config_file'], server + '_' + chan + '_ducks', duser):
        dinfo = '7?3?7?3,0,0,0,1,200,0^' + str(pc.cputime()) + ',0,75?80?80,0,0,12?12?3?3,0'
        pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan + '_ducks', duser, str(dinfo))
        rdata[server, chan]['users'][duser] = str(dinfo)
        if pc.cnfread(rdata[server, chan]['config_file'], server + '_' + chan + '_ducks', 'cache') == '0':
            pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan + '_ducks', 'cache', '1')  # ???

    # check all timed items/effects
    time_data(server, dchannel, duser, 'all-time')

    # player is bombed
    if pc.istok_n(rdata[server, chan]['bombed'], duser, ',', '^', 0) is True:
        pc.privmsg_(server, channel, user.decode() + ' > \x034Your clothes are crusty and filthy from being duck bombed. You cannot befriend ducks like this, you need new clothes.\x03')
        return

    # player is soggy
    if pc.istok_n(rdata[server, chan]['soggy'], duser, ',', '^', 0) is True:
        # determine time remaining
        ptime = pc.gettok_n(rdata[server, chan]['soggy'], duser, ',', '^', 0, 1)
        ptime = pc.cputime() - float(ptime)
        timeval = pc.timeconvert(ptime, 1)
        pc.privmsg_(server, channel, user.decode() + " > \x034Your clothes are all soggy. You cannot befriend ducks until you're dry. \x033[Time Remaining: " + str(timeval) + ']\x03')
        return

    # # check all timed items/effects
    # time_data(server, dchannel, duser, 'all-time')

    # player is fatigued and must rest
    if pc.istok_n(rdata[server, chan]['fatigue'], duser, ',', '^', 0) is True and game_rules(server, dchannel, 'fatigue') == 'on':
        ptime = pc.gettok_n(rdata[server, chan]['fatigue'], duser, ',', '^', 0, 1)
        ptime = pc.hour2() - pc.ceiling(pc.cputime() - float(ptime))
        ptime = pc.hour24() - ptime
        timeval = pc.timeconvert(ptime)
        pc.privmsg_(server, channel, user.decode() + ' > \x034You are exhausted from fatigue! \x033[Time Remaining: ' + str(timeval) + ']\x03')
        return

    # player has illegal camping penalty
    if pc.istok_n(rdata[server, chan]['illegal_camping'], duser, ',', '^', 0) is True and game_rules(server, dchannel, 'camping') == 'on':
        ptime = pc.gettok_n(rdata[server, chan]['illegal_camping'], duser, ',', '^', 0, 1)
        ptime = pc.hour2() - pc.ceiling(pc.cputime() - float(ptime))
        ptime = pc.hour24() - ptime
        timeval = pc.timeconvert(ptime)
        pc.privmsg_(server, channel, user.decode() + ' > \x034You cannot befriend ducks because you have an illegal camping penalty. \x033[Time Remaining: ' + str(timeval) + ']\x03')
        return

    # feeding/friending data
    xp = duckinfo(server, dchannel, duser, 'xp')
    bread = duckinfo(server, dchannel, duser, 'bread-b')
    mbread = duckinfo(server, dchannel, duser, 'bread-mb')
    loaf = duckinfo(server, dchannel, duser, 'bread-l')
    mloaf = duckinfo(server, dchannel, duser, 'bread-ml')
    friend = duckinfo(server, dchannel, duser, 'friend')
    level = duckinfo(server, dchannel, duser, 'level')
    levelup = duckinfo(server, dchannel, duser, 'levelup')
    best = duckinfo(server, dchannel, duser, 'best')
    ftg_points = int(pc.gettok(duckinfo(server, dchannel, duser, 'fatigue'), 0, '^'))  # fatigue points

    # bread box lock
    if pc.istok_n(rdata[server, chan]['bread_lock'], duser, ',', '^', 0) is True and ducksdata(server, dchannel) == 0:
        useleft = pc.gettok_n(rdata[server, chan]['bread_lock'], duser, ',', '^', 0, 1)
        if int(useleft) == 1:
            useleft = 0
            user_data(server, dchannel, duser, 'bread_lock', 'rem')
        if int(useleft) > 1:
            useleft = int(useleft) - 1
            user_data(server, dchannel, duser, 'bread_lock', 'edit', str(useleft))
        pc.privmsg_(server, channel, user.decode() + ' > \x0314*Bzzt..Click*\x03     \x034BREAD BOX LOCKED   [' + str(useleft) + ']\x03')
        return

    # out of bread
    if int(bread) == 0 and pc.istok_n(rdata[server, chan]['popcorn'], duser, ',', '^', 0) is False:
        if game_rules(server, dchannel, 'infammo') == 'on':
            pc.privmsg_(server, channel, user.decode() + " > \x0314*BZZT*\x03     \x034EMPTY BOX\x03 | Bread pieces:\x034 0\x03/" + str(mbread) + " | Loaf: \x02\x033Inf\x02\x03   [\x02Reloaf\x02 your bread box.]")
        if game_rules(server, dchannel, 'infammo') == 'off':
            pc.privmsg_(server, channel, user.decode() + " > \x0314*BZZT*\x03     \x034EMPTY BOX\x03 | Bread pieces:\x034 0\x03/" + str(mbread) + " | Loaf: " + str(loaf) + "/" + str(mloaf) + '   [\x02Reloaf\x02 your bread box.]')
        return

    # tosses a peice of bread (doesn't have popcorn)
    if pc.istok_n(rdata[server, chan]['popcorn'], duser, ',', '^', 0) is False:
        bread = int(bread) - 1
        duckinfo(server, dchannel, duser, 'bread-b', str(bread))

    # tosses a peice of popcorn (doesn't use bread)
    if pc.istok_n(rdata[server, chan]['popcorn'], duser, ',', '^', 0) is True:
        popc = pc.gettok_n(rdata[server, chan]['popcorn'], duser, ',', '^', 0, 1)
        if int(popc) == 1:
            user_data(server, dchannel, duser, 'popcorn', 'rem')
            popped = True
            popc = 0
        if int(popc) > 1:
            popc = int(popc) - 1
            user_data(server, dchannel, duser, 'popcorn', 'edit', str(popc))

    # add 1 fatigue point per toss here
    if game_rules(server, dchannel, 'fatigue') == 'on':
        ftg_points = ftg_points + 1
        duckinfo(server, dchannel, duser, 'fatigue', str(ftg_points) + '^' + str(pc.cputime()))

    # no duck in the area
    if ducksdata(server, dchannel) == 0:

        # deduct xp
        rxp = pc.rand(1, 2)
        if int(xp) >= 10000 or int(level) >= 10:
            rxp = rxp + pc.rand(5, 6)
        elif int(xp) >= 5000 and int(xp) < 10000 and int(level) < 10:
            rxp = rxp + pc.rand(4, 5)
        elif int(xp) < 5000 and int(xp) >= 1500:
            rxp = rxp + pc.rand(2, 3)
        # deduction
        if int(xp) <= rxp:
            xp = 0
        if int(xp) > rxp:
            xp = int(xp) - rxp
        duckinfo(server, dchannel, duser, 'xp', str(xp))

        # has popcorn
        if pc.istok_n(rdata[server, chan]['popcorn'], duser, ',', '^', 0) is True or popped is True:
            pc.privmsg_(server, channel, user.decode() + ' > Tosses a piece of popcorn at nothing? There are no ducks in the area. \x034[-1 Popcorn] [-' + str(rxp) + ' xp]\x03')
            return

        # bread (does not have popcorn)
        if pc.istok_n(rdata[server, chan]['popcorn'], duser, ',', '^', 0) is False:
            pc.privmsg_(server, channel, user.decode() + ' > Tosses a piece of bread at nothing? There are no ducks in the area. \x034[-1 Bread] [-' + str(rxp) + ' xp]\x03')
            return

    # duck exists in the area
    if ducksdata(server, dchannel) > 0:

        # fatigue check here (miss if fatigue is too high)
        # if ftg_points >= 90 and ftg_points <= 100:
        if game_rules(server, dchannel, 'fatigue') == 'on':
            if 80 <= ftg_points < 100:
                friendornot = pc.rand(1, 170)
                if friendornot > int(rdata[server, chan]['friendrate']):
                    rxp = pc.rand(1, 2)
                    if int(xp) >= 10000 or int(level) >= 10:
                        rxp = rxp + pc.rand(5, 6)
                    elif int(xp) >= 5000 and int(xp) < 10000 and int(level) < 10:
                        rxp = rxp + pc.rand(4, 5)
                    elif int(xp) < 5000 and int(xp) >= 1500:
                        rxp = rxp + pc.rand(2, 3)
                    # deduct xp
                    if int(xp) <= rxp:
                        xp = 0
                    if int(xp) > rxp:
                        xp = int(xp) - rxp
                    duckinfo(server, dchannel, duser, 'xp', str(xp))
                    pc.privmsg_(server, channel, duser + " > \x034UNLUCKY\x03     \x034You tossed in the wrong direction due to fatigue!     [-" + str(rxp) + ' xp]\x03')
                    return

            # player has collapsed from fatigue!
            if ftg_points >= 100:
                rxp = pc.rand(1, 2)
                if int(xp) >= 10000 or int(level) >= 10:
                    rxp = rxp + pc.rand(5, 6)
                elif int(xp) >= 5000 and int(xp) < 10000 and int(level) < 10:
                    rxp = rxp + pc.rand(4, 5)
                elif int(xp) < 5000 and int(xp) >= 1500:
                    rxp = rxp + pc.rand(2, 3)
                # deduct xp
                if int(xp) <= rxp:
                    xp = 0
                if int(xp) > rxp:
                    xp = int(xp) - rxp
                duckinfo(server, dchannel, duser, 'xp', str(xp))
                if rdata[server, chan]['fatigue'] == '0':
                    rdata[server, chan]['fatigue'] = duser + '^' + str(pc.cputime())
                else:
                    rdata[server, chan]['fatigue'] = rdata[server, chan]['fatigue'] + ',' + duser + '^' + str(pc.cputime())
                pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'fatigue', rdata[server, chan]['fatigue'])
                pc.privmsg_(server, channel, user.decode() + ' > \x034has collapsed from fatigue and must rest for 2 hours!   [-' + str(rxp) + ' xp]\x03')
                return

        # player is bedazzled
        if pc.istok_n(rdata[server, chan]['bedazzled'], duser, ',', '^', 0) is True:
            # deduct xp
            rxp = pc.rand(1, 2)
            if int(xp) >= 10000 or int(level) >= 10:
                rxp = rxp * 6
            elif int(xp) >= 5000 and int(xp) < 10000 and int(level) < 10:
                rxp = rxp * 4
            elif int(xp) < 5000 and int(xp) >= 1500:
                rxp = rxp * 2
            
            if int(xp) <= rxp:
                xp = 0
            if int(xp) > rxp:
                xp = int(xp) - rxp
            duckinfo(server, dchannel, duser, 'xp', str(xp))
            pc.privmsg_(server, channel, duser + " > \x034UNLUCKY\x03     You tossed in the wrong direction because you're bedazzled!     \x034[-" + str(rxp) + ' xp] [Bedazzled]\x03')
            return

        # determine duck
        duckdata = '0'
        duckid = ''
        duck_time = '0'
        for x in range(len(rdata[server, chan]['duck'])):
            if rdata[server, chan]['duck'][x] == '0':
                continue
            if rdata[server, chan]['duck'][x] != '0':
                duckdata = rdata[server, chan]['duck'][x]
                duckid = str(x)
                duck_time = pc.gettok(duckdata, 0, ',')
                break

        # determine friend or not
        # normal duck
        friendornot = pc.rand(1, 100)

        # normal-gold duck
        if pc.gettok(duckdata, 1, ',') == 'gold':
            friendornot = pc.rand(1, 200)
        # golden duck
        if pc.gettok(duckdata, 1, ',') == 'golden':
            friendornot = pc.rand(1, 140)

        # has popcorn
        if pc.istok_n(rdata[server, chan]['popcorn'], duser, ',', '^', 0) is True:
            friendornot = int(friendornot) - 15

        # unlucky
        # mprint(f'Unlucky, missed bread ---------------------------------------')
        if int(friendornot) > int(rdata[server, chan]['friendrate']):
            rxp = pc.rand(1, 2)
            if int(xp) >= 10000 or int(level) >= 10:
                rxp = rxp + pc.rand(5, 6)
            elif int(xp) >= 5000 and int(xp) < 10000 and int(level) < 10:
                rxp = rxp + pc.rand(4, 5)
            elif int(xp) < 5000 and int(xp) >= 1500:
                rxp = rxp + pc.rand(2, 3)
            if pc.gettok(duckdata, 1, ',') == 'golden':
                rxp = int(rxp) + pc.rand(1, 3)
            # deduct xp
            if int(xp) <= rxp:
                xp = 0
            if int(xp) > rxp:
                xp = int(xp) - rxp
            duckinfo(server, dchannel, duser, 'xp', str(xp))

            # normal duck
            # mprint(f'normal duck unlucky missed bread ----------------------------')
            if pc.gettok(duckdata, 1, ',') == 'normal':
                pc.privmsg_(server, channel, user.decode() + " > \x034UNLUCKY\x03     The duck didn't seem to notice. Try again.     \x02\\_O<   QUACK\x02    \x034[-" + str(rxp) + ' xp]\x03')
                return

            # normal-gold
            # mprint(f'normal-gold duck unlucky missed bread ----------------------------')
            if pc.gettok(duckdata, 1, ',') == 'gold':

                # Add 1 point to variable xp multiplier
                varxp = int(rdata[server, chan]['golduckxp'][int(duckid)]) + 1
                rdata[server, chan]['golduckxp'][int(duckid)] = int(varxp)

                # first miss, not golden yet
                if pc.numtok(duckdata, ',') == 4:
                    duckdata = duckdata + ',1'
                    rdata[server, chan]['duck'][int(duckid)] = duckdata
                    pc.privmsg_(server, channel, user.decode() + " > \x034UNLUCKY\x03     The duck didn't seem to notice. Try again.     \x02\\_O<   QUACK\x02    \x034[-" + str(rxp) + ' xp]\x03')
                    return

                # 2nd miss determine if duck will turn golden
                if pc.numtok(duckdata, ',') == 5 and pc.gettok(duckdata, 1, ',') == 'gold':
                    if int(pc.gettok(duckdata, 4, ',')) >= 1:
                        duckstat = pc.rand(4, 7)
                        duckdata = pc.gettok(duckdata, 0, ',') + ',golden,' + str(duckstat) + ',' + pc.gettok(duckdata, 3, ',')
                        rdata[server, chan]['duck'][int(duckid)] = duckdata
                        pc.privmsg_(server, channel, user.decode() + " > \x034UNLUCKY\x03     The duck didn't seem to notice. Try again.\x037     \x02\\_O<   * GOLDEN DUCK DETECTED *\x02\x03")
                        return
            # golden
            # mprint(f'golden duck unlucky missed bread ----------------------------')
            if pc.gettok(duckdata, 1, ',') == 'golden':

                # Add 1 point to variable xp multiplier
                varxp = int(rdata[server, chan]['golduckxp'][int(duckid)]) + 1
                rdata[server, chan]['golduckxp'][int(duckid)] = int(varxp)

                pc.privmsg_(server, channel, user.decode() + " > \x034UNLUCKY\x03     The GOLDEN DUCK didn't seem to notice. Try again.     \x02\\_O<   QUACK\x02    \x034[-" + str(rxp) + ' xp]\x03')
                return

        # friend
        if int(friendornot) <= int(rdata[server, chan]['friendrate']):

            # normal duck
            # mprint(f'Normal Duck Friend -----------------------------')
            if pc.gettok(duckdata, 1, ',') == 'normal':

                # top stat counter add one friend
                t_stat(server, channel.decode(), 'add-bef')

                # reaction time
                reacttime = round(pc.cputime() - float(duck_time), 2)
                if best == '0':
                    duckinfo(server, dchannel, duser, 'best', str(reacttime))
                if float(best) > reacttime:
                    duckinfo(server, dchannel, duser, 'best', str(reacttime))

                # increase friends
                friend = int(friend) + 1
                duckinfo(server, dchannel, duser, 'friend', str(friend))

                # increase xp - does not have lucky charm
                if pc.istok_n(rdata[server, chan]['lucky_charm'], duser, ',', '^', 0) is False:
                    exp = rdata[server, chan]['duckexp']
                    xp = int(xp) + exp
                    duckinfo(server, dchannel, duser, 'xp', str(xp))
                    wooid = 'bread'
                    if pc.istok_n(rdata[server, chan]['popcorn'], duser, ',', '^', 0) is True or popped is True:
                        wooid = 'popcorn'
                    pc.privmsg_(server, channel, user.decode() + ' > \x0314FRIEND\x03     The duck ate the piece of ' + str(wooid) + ' in ' + str(reacttime) + ' seconds!     \x02\\_O<   QUAACK!\x02\x033   [+' + str(exp) + ' xp] [BEFRIENDED DUCKS: ' + str(friend) + ']\x03')

                # increase xp - has lucky charm
                if pc.istok_n(rdata[server, chan]['lucky_charm'], duser, ',', '^', 0) is True:
                    lcxp = pc.gettok_n(rdata[server, chan]['lucky_charm'], duser, ',', '^', 0, 2)
                    exp = rdata[server, chan]['duckexp'] + int(lcxp)
                    xp = int(xp) + exp
                    duckinfo(server, dchannel, duser, 'xp', str(xp))
                    wooid = 'bread'
                    if pc.istok_n(rdata[server, chan]['popcorn'], duser, ',', '^', 0) is True or popped is True:
                        wooid = 'popcorn'
                    pc.privmsg_(server, channel, user.decode() + ' > \x0314FRIEND\x03     The duck ate the piece of ' + str(wooid) + ' in ' + str(reacttime) + ' seconds!     \x02\\_O<   QUAACK!\x02\x033   [+' + str(exp) + ' xp - Lucky Charm] [BEFRIENDED DUCKS: ' + str(friend) + ']\x03')

                # reset duck info
                rdata[server, chan]['duck'][int(duckid)] = '0'
                rdata[server, chan]['golduckxp'][int(duckid)] = '0'
                rdata[server, chan]['timer'] = pc.cputime()

                # silent rearm (for !bang)
                if game_rules(server, dchannel, 'gunconf') == 'on' and game_rules(server, dchannel, 'bang') == 'on':
                    ctrl_data(server, dchannel, '0', 'confiscated', 'clear')

                # searching the bushes
                if int(game_rules(server, dchannel, 'thebushes')) > 0:
                    thebushes = game_rules(server, dchannel, 'thebushes')
                    searchbush = pc.rand(1, 100)
                    if int(searchbush) <= int(thebushes):
                        bushes = bush_search(server, dchannel, user.decode())
                        pc.privmsg_(server, channel, user.decode() + ' > ' + str(bushes))
                # check for level up
                if int(xp) >= int(levelup):
                    level_up(server, dchannel, user.decode())

                # camping counter (to determine illegal camping)
                if pc.istok_n(rdata[server, chan]['camping_permit'], duser, ',', '^', 0) is False and game_rules(server, dchannel, 'camping') == 'on':
                    # already has a camp count
                    if pc.istok_n(rdata[server, chan]['camp_count'], duser, ',', '^', 0) is True:
                        currentcount = pc.gettok_n(rdata[server, chan]['camp_count'], duser, ',', '^', 0, 2)
                        newcount = int(currentcount) + 1
                        ctrl_data(server, dchannel, duser, 'camp_count', 'edit', str(newcount))
                    # no camp count, set
                    else:
                        ctrl_data(server, dchannel, duser, 'camp_count', 'add')

                # check for illegal camping
                if pc.istok_n(rdata[server, chan]['camping_permit'], duser, ',', '^', 0) is False and game_rules(server, dchannel, 'camping') == 'on':
                    campcount = pc.gettok_n(rdata[server, chan]['camp_count'], duser, ',', '^', 0, 2)
                    camping = pc.gettok(rdata[server, chan]['rules'], 6, ',')
                    camptime = pc.gettok(camping, 1, '^')
                    campconfig = pc.gettok(camping, 0, '^')
                    # illegal camping!
                    if int(campcount) >= int(campconfig):
                        ctrl_data(server, dchannel, duser, 'camp_count', 'rem')
                        cctok = user.decode() + '^' + str(pc.cputime())
                        if rdata[server, chan]['illegal_camping'] == '0':
                            rdata[server, chan]['illegal_camping'] = cctok
                        else:
                            rdata[server, chan]['illegal_camping'] = rdata[server, chan]['illegal_camping'] + ',' + cctok
                        pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'illegal_camping', rdata[server, chan]['illegal_camping'])
                        pc.privmsg_(server, channel, user.decode() + ' > Has been penalized for illegal camping! ' + user.decode() + ' cannot hunt for 2 hours. \x034[Illegal Camping]')

                # add 2 fatigue points for normal duck
                if game_rules(server, dchannel, 'fatigue') == 'on':
                    ftg_points = ftg_points + 2
                    duckinfo(server, dchannel, duser, 'fatigue', str(ftg_points) + '^' + str(pc.cputime()))
                return

            # normal-gold duck
            # mprint(f'normal-gold duck ate the bread---------------------------')
            if pc.gettok(duckdata, 1, ',') == 'gold':
                ddmg = 1
                woid = 'bread'
                # has popcorn
                if pc.istok_n(rdata[server, chan]['popcorn'], duser, ',', '^', 0) is True or popped is True:
                    ddmg = 2
                    woid = 'popcorn'

                duckhp = pc.gettok(duckdata, 2, ',')
                duckhp = int(duckhp) - int(ddmg)
                duckstat = pc.gettok(duckdata, 0, ',') + ',golden,' + str(duckhp) + ',' + pc.gettok(duckdata, 3, ',')
                rdata[server, chan]['duck'][int(duckid)] = duckstat
                pc.privmsg_(server, channel, user.decode() + ' > \x0314QUACK!!\x03     The duck ate the piece of ' + str(woid) + ' and kept flying! Try again.    \x034\x02\\_O< [ <3 +' + str(ddmg) + ' ]\x02\x03     \x02\x037* GOLDEN DUCK DETECTED *\x02\x03')
                return

            # golden
            # mprint(f'golden duck ate the bread--------------------------------')
            if pc.gettok(duckdata, 1, ',') == 'golden':
                duckhp = pc.gettok(duckdata, 2, ',')

                # the duck kept flying - has popcorn
                if pc.istok_n(rdata[server, chan]['popcorn'], duser, ',', '^', 0) is True or popped is True:
                    if int(duckhp) > 2:
                        ddmg = 2
                        duckhp = int(duckhp) - int(ddmg)
                        duckstat = pc.gettok(duckdata, 0, ',') + ',' + pc.gettok(duckdata, 1, ',') + ',' + str(duckhp) + ',' + pc.gettok(duckdata, 3, ',')
                        rdata[server, chan]['duck'][int(duckid)] = duckstat
                        pc.privmsg_(server, channel, user.decode() + ' > \x0314QUACK!!\x03     The GOLDEN DUCK ate the piece of popcorn and kept flying! Try again.     \x034\x02\\_O< [ <3 +' + str(ddmg) + ' ]\x02\x03')
                        return

                # the duck kept flying - bread
                if pc.istok_n(rdata[server, chan]['popcorn'], duser, ',', '^', 0) is False and int(duckhp) > 1:
                    ddmg = 1
                    duckhp = int(duckhp) - int(ddmg)
                    duckstat = pc.gettok(duckdata, 0, ',') + ',' + pc.gettok(duckdata, 1, ',') + ',' + str(duckhp) + ',' + pc.gettok(duckdata, 3, ',')
                    rdata[server, chan]['duck'][int(duckid)] = duckstat
                    pc.privmsg_(server, channel, user.decode() + ' > \x0314QUACK!!\x03     The GOLDEN DUCK ate the piece of bread and kept flying! Try again.     \x034\x02\\_O< [ <3 +' + str(ddmg) + ' ]\x02\x03')
                    return

                # befriended the golden duck
                # popcorn
                popc = False
                if pc.istok_n(rdata[server, chan]['popcorn'], duser, ',', '^', 0) is True or popped is True:
                    if int(duckhp) <= 2:
                        popc = True

                if int(duckhp) == 1 or popc is True:
                    woid = 'bread'
                    if popc is True:
                        woid = 'popcorn'
                        # popc = False
                    # reaction time determination
                    reacttime = round(pc.cputime() - float(duck_time), 2)
                    if best == '0':
                        duckinfo(server, dchannel, duser, 'best', str(reacttime))
                    if float(best) > reacttime:
                        duckinfo(server, dchannel, duser, 'best', str(reacttime))
                    # increase friends
                    friend = int(friend) + 1
                    duckinfo(server, dchannel, duser, 'friend', str(friend))

                    # top stat counter add one friend
                    t_stat(server, channel.decode(), 'add-bef')

                    # increase xp - lucky charm
                    if pc.istok_n(rdata[server, chan]['lucky_charm'], duser, ',', '^', 0) is True:
                        exp = int(rdata[server, chan]['duckexp']) * rdata[server, chan]['golduckxp'][int(duckid)]
                        lcxp = pc.gettok_n(rdata[server, chan]['lucky_charm'], duser, ',', '^', 0, 2)
                        exp = int(exp) + int(lcxp)
                        xp = int(xp) + int(exp)
                        duckinfo(server, dchannel, duser, 'xp', str(xp))
                        pc.privmsg_(server, channel, user.decode() + ' > \x0314FRIEND\x03     The GOLDEN DUCK ate the piece of ' + str(woid) + ' in ' + str(reacttime) + ' seconds!     \x02\\_0<   QUAACK!\x02\x033   [+' + str(exp) + ' xp - Lucky Charm] [BEFRIENDED DUCKS: ' + str(friend) + ']\x03')

                    # increase xp - does not have lucky charm
                    if pc.istok_n(rdata[server, chan]['lucky_charm'], duser, ',', '^', 0) is False:
                        exp = int(rdata[server, chan]['duckexp']) * rdata[server, chan]['golduckxp'][int(duckid)]
                        xp = int(xp) + int(exp)
                        duckinfo(server, dchannel, duser, 'xp', str(xp))
                        pc.privmsg_(server, channel, user.decode() + ' > \x0314FRIEND\x03     The GOLDEN DUCK ate the piece of ' + str(woid) + ' in ' + str(reacttime) + ' seconds!     \x02\\_0<   QUAACK!\x02\x033   [+' + str(exp) + ' xp] [BEFRIENDED DUCKS: ' + str(friend) + ']\x03')

                    # reset duck info
                    rdata[server, chan]['duck'][int(duckid)] = '0'
                    rdata[server, chan]['golduckxp'][int(duckid)] = '0'
                    rdata[server, chan]['timer'] = pc.cputime()

                    # silent rearm (for !bang)
                    if game_rules(server, dchannel, 'gunconf') == 'on' and game_rules(server, dchannel, 'bang') == 'on':
                        ctrl_data(server, dchannel, '0', 'confiscated', 'clear')

                    # searching the bushes
                    if int(game_rules(server, dchannel, 'thebushes')) > 0:
                        thebushes = game_rules(server, dchannel, 'thebushes')
                        searchbush = pc.rand(1, 100)
                        if int(searchbush) <= int(thebushes):
                            bushes = bush_search(server, dchannel, user.decode())
                            pc.privmsg_(server, channel, user.decode() + ' > ' + str(bushes))
                    # check for level up
                    if int(xp) >= int(levelup):
                        level_up(server, dchannel, user.decode())

                    # camping counter (to determine illegal camping)
                    if pc.istok_n(rdata[server, chan]['camping_permit'], duser, ',', '^', 0) is False and game_rules(server, dchannel, 'camping') == 'on':
                        # already has a camp count
                        if pc.istok_n(rdata[server, chan]['camp_count'], duser, ',', '^', 0) is True:
                            currentcount = pc.gettok_n(rdata[server, chan]['camp_count'], duser, ',', '^', 0, 2)
                            newcount = int(currentcount) + 1
                            ctrl_data(server, dchannel, duser, 'camp_count', 'edit', str(newcount))
                        # no camp count, set
                        else:
                            ctrl_data(server, dchannel, duser, 'camp_count', 'add')

                    # check for illegal camping
                    if pc.istok_n(rdata[server, chan]['camping_permit'], duser, ',', '^', 0) is False and game_rules(server, dchannel, 'camping') == 'on':
                        campcount = pc.gettok_n(rdata[server, chan]['camp_count'], duser, ',', '^', 0, 2)
                        camping = pc.gettok(rdata[server, chan]['rules'], 6, ',')
                        camptime = pc.gettok(camping, 1, '^')
                        campconfig = pc.gettok(camping, 0, '^')
                        # illegal camping!
                        if int(campcount) >= int(campconfig):
                            ctrl_data(server, dchannel, duser, 'camp_count', 'rem')
                            cctok = user.decode() + '^' + str(pc.cputime())
                            if rdata[server, chan]['illegal_camping'] == '0':
                                rdata[server, chan]['illegal_camping'] = cctok
                            else:
                                rdata[server, chan]['illegal_camping'] = rdata[server, chan]['illegal_camping'] + ',' + cctok
                            pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'illegal_camping', rdata[server, chan]['illegal_camping'])
                            pc.privmsg_(server, channel, user.decode() + ' > Has been penalized for illegal camping! ' + user.decode() + ' cannot hunt for 2 hours. \x034[Illegal Camping]')

                    # add 4 fatigue points for golden duck
                    if game_rules(server, dchannel, 'fatigue') == 'on':
                        ftg_points = ftg_points + 4
                        duckinfo(server, dchannel, duser, 'fatigue', str(ftg_points) + '^' + str(pc.cputime()))
                    return

# !bread or !reloaf ----------------------------------------------------------------------------------------------------
# reloaf('serverid', b'#Channel', b'Username')
def reloaf(server, channel, user):
    global rdata
    dchannel = channel.decode()
    dchannel = dchannel.lower()
    chan = dchannel.replace('#', '')

    duser = user.decode()
    # duser = duser.lower()
    # bread doesn't need to be reloaded (new player)
    if not pc.cnfexists(rdata[server, chan]['config_file'], server + '_' + chan + '_ducks', duser):
        if game_rules(server, dchannel, 'infammo') == 'on':
            pc.privmsg_(server, channel, user.decode() + " > Your bread doesn't need to be reloaded. | Bread Pieces: 12/12 | Loaf: \x02\x033Inf\x02\x03")
            return
        if game_rules(server, dchannel, 'infammo') == 'off':
            pc.privmsg_(server, channel, user.decode() + " > Your bread doesn't need to be reloaded. | Bread Pieces: 12/12 | Loaf: 3/3")
            return

    # check all timed items/effects
    time_data(server, dchannel, duser, 'all-time')

    # illegal camping penalty
    if pc.istok_n(rdata[server, chan]['illegal_camping'], duser, ',', '^', 0) is True and game_rules(server, dchannel, 'camping') == 'on':
        ptime = pc.gettok_n(rdata[server, chan]['illegal_camping'], duser, ',', '^', 0, 1)
        ptime = pc.hour2() - pc.ceiling(pc.cputime() - float(ptime))
        ptime = pc.hour24() - ptime
        timeval = pc.timeconvert(ptime)
        pc.privmsg_(server, channel, user.decode() + ' > \x034You currently have an illegal camping penalty. \x033[Time Remaining: ' + str(timeval) + ']\x03')
        return

    # player is exhuasted from fatigue
    if pc.istok_n(rdata[server, chan]['fatigue'], duser, ',', '^', 0) is True and game_rules(server, dchannel, 'fatigue') == 'on':
        ptime = pc.gettok_n(rdata[server, chan]['fatigue'], duser, ',', '^', 0, 1)
        ptime = pc.hour2() - pc.ceiling(pc.cputime() - float(ptime))
        ptime = pc.hour24() - ptime
        timeval = pc.timeconvert(ptime)
        pc.privmsg_(server, channel, user.decode() + ' > \x034You are exhausted from fatigue! \x033[Time Remaining: ' + str(timeval) + ']\x03')
        return

    # reloading bread box
    bread = duckinfo(server, dchannel, duser, 'bread-b')
    mbread = duckinfo(server, dchannel, duser, 'bread-mb')
    loaf = duckinfo(server, dchannel, duser, 'bread-l')
    mloaf = duckinfo(server, dchannel, duser, 'bread-ml')

    if int(bread) == 0:

        # out of loaf
        if int(loaf) == 0 and game_rules(server, dchannel, 'infammo') == 'off':
            pc.privmsg_(server, channel, user.decode() + ' > \x034You are out of bread loaves.\x03 | Bread Pieces:\x034 0\x03/' + str(mbread) + ' | Loaf:\x034 0\x03/' + str(mloaf))
            return

        # successful reload
        if game_rules(server, dchannel, 'infammo') == 'off':
            loaf = int(loaf) - 1
            bread = int(mbread)
            duckinfo(server, dchannel, duser, 'bread-l', str(loaf))
            duckinfo(server, dchannel, duser, 'bread-b', str(bread))
            pc.privmsg_(server, channel, user.decode() + ' > \x0314*Shmp..CLICK*\x03     You reload your bread box. | Bread Pieces: ' + str(bread) + '/' + str(mbread) + ' | Loaf: ' + str(loaf) + '/' + str(mloaf))
            return

        if game_rules(server, dchannel, 'infammo') == 'on':
            bread = int(mbread)
            duckinfo(server, dchannel, duser, 'bread-b', str(mbread))
            pc.privmsg_(server, channel, user.decode() + ' > \x0314*Shmp..CLICK*\x03     You reload your bread box. | Bread Pieces: ' + str(bread) + '/' + str(mbread) + ' | Loaf: \x02\x033Inf\x02\x03')
            return

    # doesn't need to be reloaded (regular player)
    if int(bread) > 0:
        if game_rules(server, dchannel, 'infammo') == 'on':
            pc.privmsg_(server, channel, user.decode() + " > your bread box doesn't need to be reloaded. | Bread Pieces: " + str(bread) + '/' + str(mbread) + ' | Loaf: \x02\x033Inf\x02\x03')
            return
        if game_rules(server, dchannel, 'infammo') == 'off':
            pc.privmsg_(server, channel, user.decode() + " > your bread box doesn't need to be reloaded. | Bread Pieces: " + str(bread) + '/' + str(mbread) + ' | Loaf: ' + str(loaf) + '/' + str(mloaf))
            return
    return

# ======================================================================================================================
# !bomb ----------------------------------------------------------------------------------------------------------------
# Duck Bomb
# duck_bomb('serverid', '#channel', 'user', 'target')
# rdata[server, chan]['duck_bomb'] = Username1^Bombs^Time,Username2^Bombs^Time,Username3^Bombs^Time,etc
# rdata[server, chan]['bombed'] = Username1,Username2,Username3,etc
def duck_bomb(server, channel, user, target):
    global rdata
    chan = channel.replace('#', '')
    dsect = server + '_' + chan + '_ducks'

    # user hasn't played
    if pc.cnfexists(rdata[server, chan]['config_file'], dsect, user) is False:
        pc.privmsg_(server, channel.encode(), user + ' > You have not played yet.')
        return

    # check all timed items/effects
    time_data(server, channel, user, 'all-time')

    # user isn't in the channel
    if pc.is_on_chan(server, channel.encode(), target.encode()) is False:
        pc.privmsg_(server, channel.encode(), target + ' is not in the channel.')
        return

    # recently hit limit within last 24 hours
    if pc.istok_n(rdata[server, chan]['duck_bomb'], user, ',', '^', 0) is True and int(pc.gettok_n(rdata[server, chan]['duck_bomb'], user, ',', '^', 0, 1)) <= 0:
        timeleft = pc.gettok_n(rdata[server, chan]['duck_bomb'], user, ',', '^', 0, 2)
        timemath = pc.cputime() - float(timeleft)
        timeval = pc.timeconvert(timemath)
        pc.notice_(server, user.encode(), "You've recently used your limit of duck bombings within the last 24 hours. Try again in: " + timeval)
        return

    # not enough duck friends
    friend = duckinfo(server, channel, user, 'friend')
    if int(friend) < 50:
        pc.notice_(server, user.encode(), 'You do not have enough duck friends to do this. You need 50 duck friends. You currently have: ' + str(friend) + ' duck friends.')
        return

    # can't bomb the bot
    if target.lower() == rdata[server, 'botname'].lower():
        pc.privmsg_(server, channel.encode(), 'Nice try ;-)')
        return

    # target not in channel
    # mprint(f'TARGET IS ON CHAN: {pc.is_on_chan(server, channel, target.decode())}')
    # if pc.is_on_chan(server, channel, target.decode()) is False:
    #    pc.privmsg_(server, channel, target + ' is not in the channel.')
    #    return

    # target hasn't played
    if is_player(server, channel.encode(), target.encode()) is False:
    # if pc.cnfexists(rdata[server, chan]['config_file'], dsect, target) is False:
        pc.privmsg_(server, channel.encode(), bytes(target + " has not played yet.", 'utf-8'))
        return

    target = player_case(server, channel.encode(), target.encode())

    # can't bomb yourself
    if target.lower() == user.lower():
        pc.privmsg_(server, channel.encode(), "Don't do that to yourself!")
        return

    # target is already bombed
    if pc.iistok(rdata[server, chan]['bombed'], target, ',') is True:
        pc.notice_(server, user.encode(), target + ' is currently bombed.')
        return

    # determine duck bombs - user already exists in duck_bomb list
    # rdata[server, chan]['duck_bomb'] = Username1^Bombs^Time,Username2^Bombs^Time,Username3^Bombs^Time,etc
    if pc.istok_n(rdata[server, chan]['duck_bomb'], user, ',', '^', 0) is True:
        bombent = pc.gettok_n(rdata[server, chan]['duck_bomb'], user, ',', '^', 0, 1)

        # user at limit of duck bombs in 24 hours
        if int(bombent) <= 0:
            timeleft = pc.gettok_n(rdata[server, chan]['duck_bomb'], user, ',', '^', 0, 2)
            timemath = pc.cputime() - float(timeleft)
            timeval = pc.timeconvert(timemath)
            pc.notice_(server, user.encode(), "You've recently used your limit of duck bombings within the last 24 hours. Try again in: " + timeval)
            return
        # if 1 or more bombs left
        elif int(bombent) > 0:
            # subtract bomb
            bombs = int(bombent) - 1
            # rebuild token with new data
            ctrl_data(server, channel, user, 'duck_bomb', 'edit', str(bombs))

    # determine duck bombs - add new user to duck_bomb list
    if pc.istok_n(rdata[server, chan]['duck_bomb'], user, ',', '^', 0) is False:
        ctrl_data(server, channel, user, 'duck_bomb', 'add')

    # target does not have rain coat
    # apply bombed status
    if pc.istok_n(rdata[server, chan]['rain_coat'], target, ',', '^', 0) is False:
        if rdata[server, chan]['bombed'] == '0':
            blist = target
        else:
            blist = rdata[server, chan]['bombed'] + ',' + target
        pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'bombed', blist)
        rdata[server, chan]['bombed'] = blist
        msg = user + ' > Calls in a duck bombing on ' + target + '. A squadron of 50 duck friends, flying in formation, swoop down dropping gooey duck bombs all over ' + target + ' causing the player to require new clothes!'
        pc.privmsg_(server, channel.encode(), msg)

    # target has rain coat
    if pc.istok_n(rdata[server, chan]['rain_coat'], target, ',', '^', 0) is True:
        time_data(server, channel, target, 'rain_coat', 'rem')
        msg = user + ' > Calls in a duck bombing on ' + target + '. A squadron of 50 duck friends, flying in formation, swoop down dropping duck bombs all over ' + target + '. Thanks to a Rain Coat ' + target + ' is shielded from the duck bombs, but can no longer use the Rain Coat.'
        pc.privmsg_(server, channel.encode(), msg)

    # notify user of bomb use status
    bombent = pc.gettok_n(rdata[server, chan]['duck_bomb'], user, ',', '^', 0, 1)
    if int(bombent) == 0:
        pc.notice_(server, user.encode(), 'You have reached the limit of your duck bombs. They will be replenished in 24 hours.')
        return
    if int(bombent) > 0:
        bombtime = pc.gettok_n(rdata[server, chan]['duck_bomb'], user, ',', '^', 0, 2)
        bmath = pc.cputime() - float(bombtime)
        timemsg = pc.timeconvert(bmath)
        if int(bombent) == 1:
            bombent = '1 duck bomb'
        else:
            bombent = bombent + ' duck bombs'
        pc.notice_(server, user.encode(), 'You have: ' + bombent + ' left. Bombs reset: ' + timemsg)
        return

# duckbomb counter for !bomb -------------------------------------------------------------------------------------------
# dbcount('serverid', '#channel', 'username')
# returns the total number of duck bombs a user has
def dbcount(server, channel, user):
    # user must exist in [server_chan_ducks]
    friend = duckinfo(server, channel, user, 'friend')
    friend = int(friend)

    if friend < 50:
        return 0
    elif friend >= 50 and friend < 100:
        return 1
    elif friend >= 100 and friend < 150:
        return 2
    elif friend >= 150 and friend < 200:
        return 3
    elif friend >= 200 and friend < 250:
        return 4
    elif friend >= 250 and friend < 300:
        return 5
    elif friend >= 300 and friend < 350:
        return 6
    elif friend >= 350 and friend < 400:
        return 7
    elif friend >= 400 and friend < 450:
        return 8
    elif friend >= 450 and friend < 500:
        return 9
    elif friend >= 500:
        return 10
    # 3rr0r d035 n0t c0mput3 :P
    else:
        return -1

# ======================================================================================================================
# !topduck -------------------------------------------------------------------------------------------------------------
# topduck('serverid', b'#channel')
def topduck(server, channel):
    global rdata
    dchannel = channel.decode()
    dchannel = dchannel.lower()
    chan = dchannel.replace('#', '')
    sect = server + '_' + chan + '_ducks'

    # No players
    if pc.cnfread(rdata[server, chan]['config_file'], sect, 'cache') == '0':
        pc.privmsg_(server, channel, 'There are currently no top ducks.')
        return

    # build token list of players in server_chan_ducks
    ducklist = cnfbuild(rdata[server, chan]['config_file'], sect)

    # All players have 0 xp
    if ducklist == 'AP_0':
        pc.privmsg_(server, channel, 'There are currently no top ducks.')
    # only 1 top duck
    if pc.numtok(ducklist, ',') == 1:
        user = pc.gettok(ducklist, 1, '^')
        uxp = pc.gettok(ducklist, 0, '^')
        pc.privmsg_(server, channel, 'The top duck is: ' + user + ' ' + uxp + ' xp')
        return

    # 2 or more top ducks
    data = ducklist.split(',')
    datalist = []
    for x in range(len(data)):
        datalist.append(data[x])
        continue
    datalist.sort(key=lambda o: int(o.split('^')[0]), reverse=True)
    tdmsg = ''
    for x in range(len(datalist)):
        if x > 5:
            break
        newtok = pc.gettok(datalist[x], 1, '^') + ' ' + pc.gettok(datalist[x], 0, '^')
        if tdmsg == '':
            tdmsg = newtok
            continue
        else:
            tdmsg = tdmsg + ' | ' + newtok
            continue
    pc.privmsg_(server, channel, 'The top ducks are: ' + tdmsg)
    return

# ======================================================================================================================
# Returns the player names and scores from given ducks section in token string
# combine player name and xp -> Username^xp
# Cnf file and section must exist with at least 2 keys (does not include key: cache).
# Example: Username1^xp,Username2^xp,etc
def cnfbuild(filename, section):
    # Collect info
    parser = RawConfigParser()
    parser.optionxform = str
    parser.read(filename)

    tok = ''
    for name, value in parser.items(section):
        datkey = '%s' % name
        if datkey == 'cache':
            continue
        tokstring = pc.cnfread(filename, section, datkey)
        pxp = str(pc.gettok(tokstring, 3, ',')) + '^' + datkey
        pexp = pc.gettok(tokstring, 3, ',')
        if int(pexp) == 0:
            continue
        if tok == '':
            tok = pxp
            continue
        else:
            tok = tok + ',' + pxp
            continue

    if tok == '':
        return 'AP_0'
    return tok

# ======================================================================================================================
# !lastduck function
# Last Duck
def last_duck(server, channel, user):
    global rdata
    chan = channel.replace('#', '')

    if ducksdata(server, channel) <= 0:
        last_time = pc.cputime() - float(rdata[server, chan]['timer'])
        last_time = float(pc.hour24()) - last_time
        mesg = pc.timeconvert(last_time)
        pc.privmsg_(server, channel.encode(), user + ' > The last duck was seen: ' + mesg + ' ago.')
        return
    else:
        if game_rules(server, channel.lower(), 'bang') == 'off':
            pc.privmsg_(server, channel.encode(), user + ' > There is currently a duck in the area!')
        else:
            pc.privmsg_(server, channel.encode(), user + ' > There is currently a duck in the area, fire!')
        return
# ======================================================================================================================
# Level Up function
def level_up(server, channel, user):
    # pc.privmsg_(server, channel.encode(), 'Level up!')

    # increase level by 1
    level = duckinfo(server, channel, user, 'level')
    level = int(level) + 1
    duckinfo(server, channel, user, 'level', str(level))

    # increase next level up
    xp = duckinfo(server, channel, user, 'xp')
    levelup = int(xp) + 800
    if int(xp) > 10000:
        levelup = int(xp) + 2400
    if 10000 > int(xp) > 5000:
        levelup = int(xp) + 1600
    duckinfo(server, channel, user, 'levelup', str(levelup))

    # draw prize
    bang = game_rules(server, channel, 'bang')
    drawprize = pc.rand(1, 4)
    prize = ''
    prizedesc = ''

    # prize 1 full ammo
    if drawprize == 1:
        if bang == 'on':
            prize = 'Ammo Fill-up'
            prizedesc = 'Ammo has been filled.'

            mrounds = duckinfo(server, channel, user, 'ammo-mr')
            duckinfo(server, channel, user, 'ammo-r', str(mrounds))
            mmags = duckinfo(server, channel, user, 'ammo-mm')
            duckinfo(server, channel, user, 'ammo-m', str(mmags))

        if bang == 'off':
            prize = 'Bread Fill-up'
            prizedesc = 'Bread has been filled.'

            mbread = duckinfo(server, channel, user, 'bread-mb')
            duckinfo(server, channel, user, 'bread-b', str(mbread))
            mloaf = duckinfo(server, channel, user, 'bread-ml')
            duckinfo(server, channel, user, 'bread-l', str(mloaf))

    # prize 2 rain coat
    if drawprize == 2:
        prize = 'Rain Coat'
        prizedesc = 'This will prevent getting and soggy and shield against a duck bomb for 24 hours.'
        time_data(server, channel, user, 'rain_coat', 'add')

    # prize 3 sun glasses
    if drawprize == 3:
        prize = 'Sunglasses'
        prizedesc = 'You are protected from bedazzlement for 24 hours.'
        time_data(server, channel, user, 'sunglasses', 'add')

    # prize 4 bread fill up or duck booklet
    if drawprize == 4:
        if bang == 'on':
            prize = 'Bread Fill-up'
            prizedesc = 'Bread has been filled.'

            mbread = duckinfo(server, channel, user, 'bread-mb')
            duckinfo(server, channel, user, 'bread-b', str(mbread))
            mloaf = duckinfo(server, channel, user, 'bread-ml')
            duckinfo(server, channel, user, 'bread-l', str(mloaf))

        if bang == 'off':
            prize = 'Duck Booklet'
            prizedesc = 'The booklet earns an extra 45 xp!'

            xp = duckinfo(server, channel, user, 'xp')
            xp = int(xp) + 45
            duckinfo(server, channel, user, 'xp', str(xp))

    pc.privmsg_(server, channel.encode(), user + ' > Has leveled up! ' + user + ' has reached level ' + str(level) + '! Prize won: ' + prize + '. ' + prizedesc)
    return

# ======================================================================================================================
# Searching the bushes function
def bush_search(server, channel, user):
    global rdata
    dchannel = channel.lower()
    chan = dchannel.replace('#', '')

    # check all timed items/effects
    time_data(server, dchannel, user, 'all-time')

    srchtxt = 'By searching the bushes around the duck, you find'
    rounds = duckinfo(server, dchannel, user, 'ammo-r')
    mrounds = duckinfo(server, dchannel, user, 'ammo-mr')
    mags = duckinfo(server, dchannel, user, 'ammo-m')
    mmags = duckinfo(server, dchannel, user, 'ammo-mm')

    xp = duckinfo(server, dchannel, user, 'xp')

    srch = pc.rand(1, 11)
    # randomizer??
    if int(srch) == 1 or int(srch) == 3 or int(srch) == 5 or int(srch) == 6 or int(srch) == 7 or int(srch) == 8 or int(srch) == 11:
        srch = pc.rand(1, 11)

    # broken lucky charm
    if int(srch) == 1:
        return srchtxt + ' a broken Lucky Charm. \x033Better luck next time.\x03'

    # fishing weight
    if int(srch) == 2:
        return srchtxt + ' a fishing weight. \x033Better luck next time.\x03'

    # a duck booklet +50 xp
    if int(srch) == 3:
        xp = int(xp) + 50
        duckinfo(server, dchannel, user, 'xp', str(xp))
        return srchtxt + ' a duck booklet. \x033[+50 xp]\x03'

    # a duck feather +5 xp
    if int(srch) == 4:
        xp = int(xp) + 5
        duckinfo(server, dchannel, user, 'xp', str(xp))
        return srchtxt + ' a duck feather. \x033[+5 xp]\x03'

    # rusty fishing lure or extra bullet (depending on conditions)
    if int(srch) == 5:
        if int(rounds) == int(mrounds) or game_rules(server, channel, 'bang') == 'off':
            return srchtxt + ' a rusty fishing lure. \x033Better luck next time.\x03'

        if int(rounds) < int(mrounds):
            rounds = int(rounds) + 1
            duckinfo(server, dchannel, user, 'ammo-r', str(rounds))
            return srchtxt + ' an extra bullet. \x033[Rounds: ' + str(rounds) + '/' + str(mrounds) + ' | Magazines: ' + str(mags) + '/' + str(mmags) + ']\x03'

    # lucky charm (duck feather if player already has lucky charm)
    if int(srch) == 6:
        # found duck feather
        if pc.istok_n(rdata[server, chan]['lucky_charm'], user, ',', '^', 0) is True:
            xp = int(xp) + 5
            duckinfo(server, dchannel, user, 'xp', str(xp))
            return srchtxt + ' a duck feather. \x033[+5 xp]\x03'
        # found lucky charm
        elif pc.istok_n(rdata[server, chan]['lucky_charm'], user, ',', '^', 0) is False:
            lcxp = pc.rand(4, 12)
            time_data(server, channel, user, 'lucky_charm', 'add', str(lcxp))
            return srchtxt + ' a Lucky Charm. \x033You will earn an extra ' + str(lcxp) + ' xp for every duck for 24 hrs.\x03'

    # golden duck feather +150 xp
    if int(srch) == 7:
        xp = int(xp) + 150
        duckinfo(server, dchannel, user, 'xp', str(xp))
        return srchtxt + ' a golden duck feather. \x033[+150 xp]\x03'

    # frog +25 xp
    if int(srch) == 8:
        xp = int(xp) + 25
        duckinfo(server, dchannel, user, 'xp', str(xp))
        return srchtxt + ' a frog.    * RIBBIT * \x033[+25 xp]\x03'

    # sunglasses (if player already has sunglasses, rusty fishing lure)
    if int(srch) == 9:
        if pc.istok_n(rdata[server, chan]['sunglasses'], user, ',', '^', 0) is True:
            return srchtxt + ' a rusty fishing lure. \x033Better luck next time.\x03'
        else:
            time_data(server, channel, user, 'sunglasses', 'add')
            return srchtxt + ' a pair of Sunglasses. \x033You are now protected from bedazzlement for 24 hours.\x03'

    # second frog +25 xp
    if int(srch) == 10:
        xp = int(xp) + 25
        duckinfo(server, dchannel, user, 'xp', str(xp))
        return srchtxt + ' a frog.    * RIBBIT * \x033[+25 xp]\x03'

    # a duck enthusiast booklet +175 xp
    if int(srch) == 11:
        xp = int(xp) + 175
        duckinfo(server, dchannel, user, 'xp', str(xp))
        return srchtxt + ' a duck enthusiast booklet. \x033[+175 xp]\x03'

# ======================================================================================================================
# User Data handles type 5 (non-timed) item user data: trigger_lock, bread_lock, expl_ammo, popcorn
def user_data(server, channel, user, dataname, args, data=''):
    global rdata
    # dchannel = channel.decode()
    dchannel = channel.lower()
    chan = dchannel.replace('#', '')
    # duser = user.decode()
    duser = user

    # dataname can be one of these: trigger_lock, bread_lock, expl_ammo, popcorn ---------------------------------------
    # see functon eff_type() for return values
    if eff_type(dataname) == 5:
        # adds a new entry to the data list for dataname ---------------------------------------------------------------
        # user_data('serverid', b'#channel', b'username', 'data_name', 'add', 'newdata')
        if args == 'add' and data != '':
            newdat = duser + '^' + str(data)
            if rdata[server, chan][dataname] != '0':
                rdata[server, chan][dataname] = rdata[server, chan][dataname] + ',' + newdat
            if rdata[server, chan][dataname] == '0':
                rdata[server, chan][dataname] = newdat
            pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, dataname, rdata[server, chan][dataname])
            return 1
        # finds and overwrites existing entry --------------------------------------------------------------------------
        # user_data('serverid', b'#channel', b'username', 'data_name', 'edit', 'newdata')
        if args == 'edit':
            token = rdata[server, chan][dataname].split(',')
            newstring = '0'
            for x in range(len(token)):
                if pc.gettok(token[x], 0, '^') == duser:
                    token[x] = duser + '^' + str(data)
                if newstring != '0':
                    newstring = newstring + ',' + token[x]
                    continue
                if newstring == '0':
                    newstring = token[x]
                    continue
            rdata[server, chan][dataname] = newstring
            pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, dataname, rdata[server, chan][dataname])
            return 1
        # finds and removes username's entry from data_name ------------------------------------------------------------
        # user_data('serverid', b'#channel', b'username', 'data_name', 'rem')
        if args == 'rem':
            token = rdata[server, chan][dataname].split(',')
            newstring = '0'
            for x in range(len(token)):
                if pc.gettok(token[x], 0, '^') == duser:
                    continue
                if newstring != '0':
                    newstring = newstring + ',' + token[x]
                    continue
                if newstring == '0':
                    newstring = token[x]
                    continue
            rdata[server, chan][dataname] = newstring
            pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, dataname, rdata[server, chan][dataname])
            return 1

# ======================================================================================================================
# Total stats functions - REPLACEMENT FOR totalshot/tshot from v1.1.4

# !tstat (or !tshot), !t_day, !t_week, !t_month -----------------------------------------------------------------------
# tstat('server', '#channel', <daily,weekly,monthly,total>)
def tstat(server, channel, args=''):
    global rdata
    chan = channel.decode()
    chan = chan.replace('#', '')
    chan = chan.lower()

    top_day = rdata[server, chan]['top_stat']['daily'].split('^')
    top_week = rdata[server, chan]['top_stat']['weekly'].split('^')
    top_month = rdata[server, chan]['top_stat']['monthly'].split('^')
    top_total = rdata[server, chan]['top_stat']['totalstat'].split('^')

    # !tstat or !tshot
    if args == 'total':
        pc.privmsg_(server, channel, "\x033[Super DuckHunt] " + channel.decode() + " Total Duck Statistics:\x037 [\x034Today:\x037 " + top_day[0] + " shot | " + top_day[1] + " fed] [\x034This week:\x037 " + top_week[0] + " shot | " + top_week[1] + " fed] [\x034This month:\x037 " + top_month[0] + " shot | " + top_month[1] + " fed] [\x034Since last reset:\x037 " + top_total[0] + " shot | " + top_total[1] + " fed]\x03")
        return

    # !daily
    if args == 'daily':
        pc.privmsg_(server, channel, "\x033[Super DuckHunt] " + channel.decode() + " Daily Duck Statistics:\x037 " + top_day[0] + " shot | " + top_day[1] + " fed\x03")
        return

    # !weekly
    if args == 'weekly':
        pc.privmsg_(server, channel, "\x033[Super DuckHunt] " + channel.decode() + " Weekly Duck Statistics:\x037 " + top_week[0] + " shot | " + top_week[1] + " fed\x03")
        return

    # !monthly
    if args == 'monthly':
        pc.privmsg_(server, channel, "\x033[Super DuckHunt] " + channel.decode() + " Monthly Duck Statistics:\x037 " + top_month[0] + " shot | " + top_month[1] + " fed\x03")
        return
    return

# t_stat counter and reset control, adds statistics and resets data ----------------------------------------------------
# t_stat('server', '#channel', <add-bang,add-bef,reset>, <day,week,month,total>)
def t_stat(server, channel, args, ext=''):
    global rdata
    chan = channel.replace('#', '')
    chan = chan.lower()

    top_day = rdata[server, chan]['top_stat']['daily'].split('^')
    top_week = rdata[server, chan]['top_stat']['weekly'].split('^')
    top_month = rdata[server, chan]['top_stat']['monthly'].split('^')
    top_total = rdata[server, chan]['top_stat']['totalstat'].split('^')

    # t_stat('server', '#channel', 'add-bang')
    if args == 'add-bang':
        top_day[0] = int(top_day[0]) + 1
        top_week[0] = int(top_week[0]) + 1
        top_month[0] = int(top_month[0]) + 1
        top_total[0] = int(top_total[0]) + 1

    # t_stat('server', '#channel', 'add-bef')
    if args == 'add-bef':
        top_day[1] = int(top_day[1]) + 1
        top_week[1] = int(top_week[1]) + 1
        top_month[1] = int(top_month[1]) + 1
        top_total[1] = int(top_total[1]) + 1

    # t_stat('server', '#channel', 'reset', <day,week,month,total>
    if args == 'reset':
        if ext == 'day' or ext == 'total':
            top_day[0] = 0
            top_day[1] = 0
        if ext == 'week' or ext == 'total':
            top_week[0] = 0
            top_week[1] = 0
        if ext == 'month' or ext == 'total':
            top_month[0] = 0
            top_month[1] = 0
        if ext == 'total':
            top_total[0] = 0
            top_total[1] = 0

    rdata[server, chan]['top_stat']['daily'] = str(top_day[0]) + '^' + str(top_day[1])
    rdata[server, chan]['top_stat']['weekly'] = str(top_week[0]) + '^' + str(top_week[1])
    rdata[server, chan]['top_stat']['monthly'] = str(top_month[0]) + '^' + str(top_month[1])
    rdata[server, chan]['top_stat']['totalstat'] = str(top_total[0]) + '^' + str(top_total[1])
    newstatok = rdata[server, chan]['top_stat']['daily'] + ',' + rdata[server, chan]['top_stat']['weekly'] + ',' + rdata[server, chan]['top_stat']['monthly'] + ',' + rdata[server, chan]['top_stat']['totalstat']
    pc.cnfwrite(rdata[server, chan]['config_file'], server + '_' + chan, 'topstat', newstatok)
    return

# ======================================================================================================================
# Bot Reset (resets player stats, tshot stats and effects/inventory stats
# Resets player stats and tshot stats
def stat_reset(server, channel):
    global rdata
    chan = channel.lower()
    chan = chan.replace('#', '')

    parser = RawConfigParser()
    parser.optionxform = str
    parser.read(rdata[server, chan]['config_file'])

    sect = server + '_' + chan + '_ducks'

    # clear player stats
    for name, value in parser.items(sect):
        datkey = '%s' % name
        pc.cnfdelete(rdata[server, chan]['config_file'], sect, str(datkey))
        continue
    pc.cnfwrite(rdata[server, chan]['config_file'], sect, 'cache', '0')
    rdata[server, chan]['users'] = {}

    # clear special item and effects storage
    sect = server + '_' + chan
    pc.cnfwrite(rdata[server, chan]['config_file'], sect, 'bedazzled', '0')
    rdata[server, chan]['bedazzled'] = '0'
    pc.cnfwrite(rdata[server, chan]['config_file'], sect, 'soggy', '0')
    rdata[server, chan]['soggy'] = '0'
    pc.cnfwrite(rdata[server, chan]['config_file'], sect, 'sabotage', '0')
    rdata[server, chan]['sabotage'] = '0'
    pc.cnfwrite(rdata[server, chan]['config_file'], sect, 'expl_ammo', '0')
    rdata[server, chan]['expl_ammo'] = '0'
    pc.cnfwrite(rdata[server, chan]['config_file'], sect, 'gun_grease', '0')
    rdata[server, chan]['gun_grease'] = '0'
    pc.cnfwrite(rdata[server, chan]['config_file'], sect, 'trigger_lock', '0')
    rdata[server, chan]['trigger_lock'] = '0'
    pc.cnfwrite(rdata[server, chan]['config_file'], sect, 'sunglasses', '0')
    rdata[server, chan]['sunglasses'] = '0'
    pc.cnfwrite(rdata[server, chan]['config_file'], sect, 'silencer', '0')
    rdata[server, chan]['silencer'] = '0'
    pc.cnfwrite(rdata[server, chan]['config_file'], sect, 'lucky_charm', '0')
    rdata[server, chan]['lucky_charm'] = '0'
    pc.cnfwrite(rdata[server, chan]['config_file'], sect, 'accident_insurance', '0')
    rdata[server, chan]['accident_insurance'] = '0'
    pc.cnfwrite(rdata[server, chan]['config_file'], sect, 'rain_coat', '0')
    rdata[server, chan]['rain_coat'] = '0'
    pc.cnfwrite(rdata[server, chan]['config_file'], sect, 'duck_bomb', '0')
    rdata[server, chan]['duck_bomb'] = '0'
    pc.cnfwrite(rdata[server, chan]['config_file'], sect, 'bread_lock', '0')
    rdata[server, chan]['bread_lock'] = '0'
    pc.cnfwrite(rdata[server, chan]['config_file'], sect, 'popcorn', '0')
    rdata[server, chan]['popcorn'] = '0'
    pc.cnfwrite(rdata[server, chan]['config_file'], sect, 'confiscated', '0')
    rdata[server, chan]['confiscated'] = '0'
    pc.cnfwrite(rdata[server, chan]['config_file'], sect, 'disarmed', '0')
    rdata[server, chan]['disarmed'] = '0'
    pc.cnfwrite(rdata[server, chan]['config_file'], sect, 'bombed', '0')
    rdata[server, chan]['bombed'] = '0'
    pc.cnfwrite(rdata[server, chan]['config_file'], sect, 'duck_jam', '0')
    rdata[server, chan]['duck_jam'] = '0'
    pc.cnfwrite(rdata[server, chan]['config_file'], sect, 'jammed', '0')
    rdata[server, chan]['jammed'] = '0'
    pc.cnfwrite(rdata[server, chan]['config_file'], sect, 'camping_permit', '0')
    rdata[server, chan]['camping_permit'] = '0'
    pc.cnfwrite(rdata[server, chan]['config_file'], sect, 'camp_count', '0')
    rdata[server, chan]['camp_count'] = '0'
    pc.cnfwrite(rdata[server, chan]['config_file'], sect, 'illegal_camping', '0')
    rdata[server, chan]['illegal_camping'] = '0'
    pc.cnfwrite(rdata[server, chan]['config_file'], sect, 'fatigue', '0')
    rdata[server, chan]['fatigue'] = '0'

    # reset tshot
    pc.cnfwrite(rdata[server, chan]['config_file'], sect, 'topstat', '0^0,0^0,0^0,0^0')
    rdata[server, chan]['top_stat']['daily'] = '0^0'
    rdata[server, chan]['top_stat']['weekly'] = '0^0'
    rdata[server, chan]['top_stat']['monthly'] = '0^0'
    rdata[server, chan]['top_stat']['totalstat'] = '0^0'

    return

# ======================================================================================================================
# Case Sensativity Stuff (fix for errors in the game when usernames are typed correctly but with wrong letter case)
# ----------------------------------------------------------------------------------------------------------------------
# player_case('serverid', '#channel', 'player_name')
# corrects case sensativity for a specified player name, player name must exist or will return 'err' (see: is_player())
def player_case(server, channel, user):
    global rdata
    chan = channel.decode()
    chan = chan.replace('#', '')
    chan = chan.lower()

    parser = RawConfigParser()
    parser.optionxform = str
    parser.read(rdata[server, chan]['config_file'])
    duser = user.decode()
    section = server + '_' + chan + '_ducks'
    for name, value in parser.items(section):
        datkey = '%s' % name
        if datkey == 'cache':
            continue
        if datkey.lower() == duser.lower():
            return datkey
        continue
    return 'err'

# ----------------------------------------------------------------------------------------------------------------------
# is_player('serverid', b'#channel', b'player_name')
# determines if player exists even if case sensativity does not match
def is_player(server, channel, user):
    global rdata
    chan = channel.decode()
    chan = chan.replace('#', '')
    chan = chan.lower()
    duser = user.decode()
    section = server + '_' + chan + '_ducks'

    if pc.cnfexists(rdata[server, chan]['config_file'], section, duser) is True:
        return True

    else:
        parser = RawConfigParser()
        parser.optionxform = str
        parser.read(rdata[server, chan]['config_file'])
        for name, value in parser.items(section):
            datkey = '%s' % name
            if datkey.lower() == duser.lower():
                return True
            continue
        return False

# ----------------------------------------------------------------------------------------------------------------------
# Player boost function for admins to use on players who get stuck with low xp and unable to buy ammo/bread
# player_boost('serverid', b'#channel', 'player_name')
def player_boost(server, channel, player):
    global rdata
    dchannel = channel.decode()

    if game_rules(server, dchannel, 'bang') == 'on':
        duckinfo(server, dchannel, player, 'ammo-r', '7')
        duckinfo(server, dchannel, player, 'ammo-m', '3')

    if game_rules(server, dchannel, 'bef') == 'on':
        duckinfo(server, dchannel, player, 'bread-b', '12')
        duckinfo(server, dchannel, player, 'bread-l', '3')
        loaf = 3

    xp = int(duckinfo(server, dchannel, player, 'xp'))
    xp = xp + 100
    duckinfo(server, dchannel, player, 'xp', str(xp))
    pc.privmsg_(server, channel, player + ' > Received a boost from the admins!    \x033[BOOST: +100 xp]\x03')
    return

# ======================================================================================================================
# This function creates a new config file for each server_channel instance
# (part of configparser duplicate entry error fix)
def config_build(server, channel):
    global rdata
    chan = channel.replace('#', '')
    chan = chan.lower()

    filename = rdata[server, chan]['config_file']
    chansect = server + '_' + chan  # server_channel
    ducksect = server + '_' + chan + '_ducks'  # server_channel_ducks

    # these are default settings for v1.9.9+!
    # [server_channel]
    pc.cnfwrite(filename, chansect, 'floodcheck', 'on')
    pc.cnfwrite(filename, chansect, 'maxducks', '6')
    pc.cnfwrite(filename, chansect, 'spawntime', '1800')
    pc.cnfwrite(filename, chansect, 'flytime', '1500')
    pc.cnfwrite(filename, chansect, 'duckexp', '15')
    pc.cnfwrite(filename, chansect, 'duckfear', '50')
    pc.cnfwrite(filename, chansect, 'duckgold', '40')
    pc.cnfwrite(filename, chansect, 'friendrate', '71')
    pc.cnfwrite(filename, chansect, 'relays', '0')  # Needed for later improvements
    pc.cnfwrite(filename, chansect, 'rules', '15,20,on,off,on,on,6^1,on')
    pc.cnfwrite(filename, chansect, 'bedazzled', '0')
    pc.cnfwrite(filename, chansect, 'soggy', '0')
    pc.cnfwrite(filename, chansect, 'sabotage', '0')
    pc.cnfwrite(filename, chansect, 'expl_ammo', '0')
    pc.cnfwrite(filename, chansect, 'gun_grease', '0')
    pc.cnfwrite(filename, chansect, 'trigger_lock', '0')
    pc.cnfwrite(filename, chansect, 'sunglasses', '0')
    pc.cnfwrite(filename, chansect, 'silencer', '0')
    pc.cnfwrite(filename, chansect, 'lucky_charm', '0')
    pc.cnfwrite(filename, chansect, 'accident_insurance', '0')
    pc.cnfwrite(filename, chansect, 'rain_coat', '0')
    pc.cnfwrite(filename, chansect, 'duck_bomb', '0')
    pc.cnfwrite(filename, chansect, 'bread_lock', '0')
    pc.cnfwrite(filename, chansect, 'popcorn', '0')
    pc.cnfwrite(filename, chansect, 'confiscated', '0')
    pc.cnfwrite(filename, chansect, 'disarmed', '0')  # Needed for later improvements
    pc.cnfwrite(filename, chansect, 'bombed', '0')
    pc.cnfwrite(filename, chansect, 'duck_jam', '0')
    pc.cnfwrite(filename, chansect, 'jammed', '0')
    pc.cnfwrite(filename, chansect, 'camping_permit', '0')
    pc.cnfwrite(filename, chansect, 'camp_count', '0')
    pc.cnfwrite(filename, chansect, 'illegal_camping', '0')
    pc.cnfwrite(filename, chansect, 'fatigue', '0')
    pc.cnfwrite(filename, chansect, 'hour', '0')  # Needed for later improvements
    pc.cnfwrite(filename, chansect, 'day', '0')
    pc.cnfwrite(filename, chansect, 'week', '0')
    pc.cnfwrite(filename, chansect, 'month', '0')
    pc.cnfwrite(filename, chansect, 'year', '0')  # Needed for later improvements
    pc.cnfwrite(filename, chansect, 'topstat', '0^0,0^0,0^0,0^0')

    # [server_channel_ducks]
    pc.cnfwrite(filename, ducksect, 'cache', '0')

    return