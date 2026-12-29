#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
This experiment was created using PsychoPy3 Experiment Builder (v2023.1.2),
    on June 02, 2023, at 22:34
If you publish work using this script the most relevant publication is:

    Peirce J, Gray JR, Simpson S, MacAskill M, Höchenberger R, Sogo H, Kastman E, Lindeløv JK. (2019) 
        PsychoPy2: Experiments in behavior made easy Behav Res 51: 195. 
        https://doi.org/10.3758/s13428-018-01193-y

"""

# --- Import packages ---
from psychopy import locale_setup
from psychopy import prefs
from psychopy import plugins
plugins.activatePlugins()
prefs.hardware['audioLib'] = 'ptb'
prefs.hardware['audioLatencyMode'] = '3'
from psychopy import sound, gui, visual, core, data, event, logging, clock, colors, layout
from psychopy.constants import (NOT_STARTED, STARTED, PLAYING, PAUSED,
                                STOPPED, FINISHED, PRESSED, RELEASED, FOREVER)

import numpy as np  # whole numpy lib is available, prepend 'np.'
from numpy import (sin, cos, tan, log, log10, pi, average,
                   sqrt, std, deg2rad, rad2deg, linspace, asarray)
from numpy.random import random, randint, normal, shuffle, choice as randchoice
import os  # handy system and path functions
import sys  # to get file system encoding

import psychopy.iohub as io
from psychopy.hardware import keyboard



# Ensure that relative paths start from the same directory as this script
_thisDir = os.path.dirname(os.path.abspath(__file__))
os.chdir(_thisDir)
# Store info about the experiment session
psychopyVersion = '2023.1.2'
expName = 'srtoop'  # from the Builder filename that created this script
expInfo = {
    'participant': f"{randint(0, 999999):06.0f}",
    'session': '001',
}
# --- Show participant info dialog --
dlg = gui.DlgFromDict(dictionary=expInfo, sortKeys=False, title=expName)
if dlg.OK == False:
    core.quit()  # user pressed cancel
expInfo['date'] = data.getDateStr()  # add a simple timestamp
expInfo['expName'] = expName
expInfo['psychopyVersion'] = psychopyVersion

# Data file name stem = absolute path + name; later add .psyexp, .csv, .log, etc
filename = _thisDir + os.sep + u'data/%s_%s_%s' % (expInfo['participant'], expName, expInfo['date'])

# An ExperimentHandler isn't essential but helps with data saving
thisExp = data.ExperimentHandler(name=expName, version='',
    extraInfo=expInfo, runtimeInfo=None,
    originPath='C:\\Users\\elnaz\\Desktop\\stroop\\data\\srtoop_lastrun.py',
    savePickle=True, saveWideText=True,
    dataFileName=filename)
# save a log file for detail verbose info
logFile = logging.LogFile(filename+'.log', level=logging.EXP)
logging.console.setLevel(logging.WARNING)  # this outputs to the screen, not a file

endExpNow = False  # flag for 'escape' or other condition => quit the exp
frameTolerance = 0.001  # how close to onset before 'same' frame

# Start Code - component code to be run after the window creation

# --- Setup the Window ---
win = visual.Window(
    size=(1024, 768), fullscr=True, screen=0, 
    winType='pyglet', allowStencil=False,
    monitor='testMonitor', color=[0,0,0], colorSpace='rgb',
    backgroundImage='', backgroundFit='none',
    blendMode='avg', useFBO=True, 
    units='height')
win.mouseVisible = False
# store frame rate of monitor if we can measure it
expInfo['frameRate'] = win.getActualFrameRate()
if expInfo['frameRate'] != None:
    frameDur = 1.0 / round(expInfo['frameRate'])
else:
    frameDur = 1.0 / 60.0  # could not measure, so guess
# --- Setup input devices ---
ioConfig = {}

# Setup iohub keyboard
ioConfig['Keyboard'] = dict(use_keymap='psychopy')

ioSession = '1'
if 'session' in expInfo:
    ioSession = str(expInfo['session'])
ioServer = io.launchHubServer(window=win, **ioConfig)
eyetracker = None

# create a default keyboard (e.g. to check for escape)
defaultKeyboard = keyboard.Keyboard(backend='iohub')

# --- Initialize components for Routine "welcome" ---
welcame_image = visual.ImageStim(
    win=win,
    name='welcame_image', 
    image='C:/Users/elnaz/Desktop/stroop/Picsart_23-06-02_22-27-41-207.jpg', mask=None, anchor='center',
    ori=0.0, pos=(0, 0), size=(1.2, 1.55),
    color=[1,1,1], colorSpace='rgb', opacity=None,
    flipHoriz=False, flipVert=False,
    texRes=128.0, interpolate=True, depth=0.0)
response = keyboard.Keyboard()

# --- Initialize components for Routine "Instruction" ---
instruction_image = visual.ImageStim(
    win=win,
    name='instruction_image', 
    image='C:/Users/elnaz/Desktop/stroop/Picsart_23-06-02_22-26-16-431.jpg', mask=None, anchor='center',
    ori=0.0, pos=(0, 0), size=(1.2, 1.55),
    color=[1,1,1], colorSpace='rgb', opacity=None,
    flipHoriz=False, flipVert=False,
    texRes=128.0, interpolate=True, depth=0.0)
instruction_response = keyboard.Keyboard()

# --- Initialize components for Routine "Words" ---
word_text = visual.TextStim(win=win, name='word_text',
    text='',
    font='Tahoma',
    pos=(0, 0), height=0.1, wrapWidth=None, ori=0.0, 
    color='white', colorSpace='rgb', opacity=None, 
    languageStyle='Arabic',
    depth=0.0);
word_response = keyboard.Keyboard()

# --- Initialize components for Routine "Thanks" ---
End = visual.ImageStim(
    win=win,
    name='End', 
    image='C:/Users/elnaz/Desktop/stroop/Picsart_23-06-02_22-29-22-568.jpg', mask=None, anchor='center',
    ori=0.0, pos=(0, 0), size=(1.0, 1.0),
    color=[1,1,1], colorSpace='rgb', opacity=None,
    flipHoriz=False, flipVert=False,
    texRes=128.0, interpolate=True, depth=0.0)

# Create some handy timers
globalClock = core.Clock()  # to track the time since experiment started
routineTimer = core.Clock()  # to track time remaining of each (possibly non-slip) routine 

# --- Prepare to start Routine "welcome" ---
continueRoutine = True
# update component parameters for each repeat
response.keys = []
response.rt = []
_response_allKeys = []
# keep track of which components have finished
welcomeComponents = [welcame_image, response]
for thisComponent in welcomeComponents:
    thisComponent.tStart = None
    thisComponent.tStop = None
    thisComponent.tStartRefresh = None
    thisComponent.tStopRefresh = None
    if hasattr(thisComponent, 'status'):
        thisComponent.status = NOT_STARTED
# reset timers
t = 0
_timeToFirstFrame = win.getFutureFlipTime(clock="now")
frameN = -1

# --- Run Routine "welcome" ---
routineForceEnded = not continueRoutine
while continueRoutine:
    # get current time
    t = routineTimer.getTime()
    tThisFlip = win.getFutureFlipTime(clock=routineTimer)
    tThisFlipGlobal = win.getFutureFlipTime(clock=None)
    frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
    # update/draw components on each frame
    
    # *welcame_image* updates
    
    # if welcame_image is starting this frame...
    if welcame_image.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
        # keep track of start time/frame for later
        welcame_image.frameNStart = frameN  # exact frame index
        welcame_image.tStart = t  # local t and not account for scr refresh
        welcame_image.tStartRefresh = tThisFlipGlobal  # on global time
        win.timeOnFlip(welcame_image, 'tStartRefresh')  # time at next scr refresh
        # add timestamp to datafile
        thisExp.timestampOnFlip(win, 'welcame_image.started')
        # update status
        welcame_image.status = STARTED
        welcame_image.setAutoDraw(True)
    
    # if welcame_image is active this frame...
    if welcame_image.status == STARTED:
        # update params
        pass
    
    # *response* updates
    waitOnFlip = False
    
    # if response is starting this frame...
    if response.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
        # keep track of start time/frame for later
        response.frameNStart = frameN  # exact frame index
        response.tStart = t  # local t and not account for scr refresh
        response.tStartRefresh = tThisFlipGlobal  # on global time
        win.timeOnFlip(response, 'tStartRefresh')  # time at next scr refresh
        # add timestamp to datafile
        thisExp.timestampOnFlip(win, 'response.started')
        # update status
        response.status = STARTED
        # keyboard checking is just starting
        waitOnFlip = True
        win.callOnFlip(response.clock.reset)  # t=0 on next screen flip
        win.callOnFlip(response.clearEvents, eventType='keyboard')  # clear events on next screen flip
    if response.status == STARTED and not waitOnFlip:
        theseKeys = response.getKeys(keyList=['space'], waitRelease=False)
        _response_allKeys.extend(theseKeys)
        if len(_response_allKeys):
            response.keys = _response_allKeys[-1].name  # just the last key pressed
            response.rt = _response_allKeys[-1].rt
            # a response ends the routine
            continueRoutine = False
    
    # check for quit (typically the Esc key)
    if endExpNow or defaultKeyboard.getKeys(keyList=["escape"]):
        core.quit()
        if eyetracker:
            eyetracker.setConnectionState(False)
    
    # check if all components have finished
    if not continueRoutine:  # a component has requested a forced-end of Routine
        routineForceEnded = True
        break
    continueRoutine = False  # will revert to True if at least one component still running
    for thisComponent in welcomeComponents:
        if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
            continueRoutine = True
            break  # at least one component has not yet finished
    
    # refresh the screen
    if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
        win.flip()

# --- Ending Routine "welcome" ---
for thisComponent in welcomeComponents:
    if hasattr(thisComponent, "setAutoDraw"):
        thisComponent.setAutoDraw(False)
# check responses
if response.keys in ['', [], None]:  # No response was made
    response.keys = None
thisExp.addData('response.keys',response.keys)
if response.keys != None:  # we had a response
    thisExp.addData('response.rt', response.rt)
thisExp.nextEntry()
# the Routine "welcome" was not non-slip safe, so reset the non-slip timer
routineTimer.reset()

# --- Prepare to start Routine "Instruction" ---
continueRoutine = True
# update component parameters for each repeat
instruction_response.keys = []
instruction_response.rt = []
_instruction_response_allKeys = []
# keep track of which components have finished
InstructionComponents = [instruction_image, instruction_response]
for thisComponent in InstructionComponents:
    thisComponent.tStart = None
    thisComponent.tStop = None
    thisComponent.tStartRefresh = None
    thisComponent.tStopRefresh = None
    if hasattr(thisComponent, 'status'):
        thisComponent.status = NOT_STARTED
# reset timers
t = 0
_timeToFirstFrame = win.getFutureFlipTime(clock="now")
frameN = -1

# --- Run Routine "Instruction" ---
routineForceEnded = not continueRoutine
while continueRoutine:
    # get current time
    t = routineTimer.getTime()
    tThisFlip = win.getFutureFlipTime(clock=routineTimer)
    tThisFlipGlobal = win.getFutureFlipTime(clock=None)
    frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
    # update/draw components on each frame
    
    # *instruction_image* updates
    
    # if instruction_image is starting this frame...
    if instruction_image.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
        # keep track of start time/frame for later
        instruction_image.frameNStart = frameN  # exact frame index
        instruction_image.tStart = t  # local t and not account for scr refresh
        instruction_image.tStartRefresh = tThisFlipGlobal  # on global time
        win.timeOnFlip(instruction_image, 'tStartRefresh')  # time at next scr refresh
        # add timestamp to datafile
        thisExp.timestampOnFlip(win, 'instruction_image.started')
        # update status
        instruction_image.status = STARTED
        instruction_image.setAutoDraw(True)
    
    # if instruction_image is active this frame...
    if instruction_image.status == STARTED:
        # update params
        pass
    
    # *instruction_response* updates
    waitOnFlip = False
    
    # if instruction_response is starting this frame...
    if instruction_response.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
        # keep track of start time/frame for later
        instruction_response.frameNStart = frameN  # exact frame index
        instruction_response.tStart = t  # local t and not account for scr refresh
        instruction_response.tStartRefresh = tThisFlipGlobal  # on global time
        win.timeOnFlip(instruction_response, 'tStartRefresh')  # time at next scr refresh
        # add timestamp to datafile
        thisExp.timestampOnFlip(win, 'instruction_response.started')
        # update status
        instruction_response.status = STARTED
        # keyboard checking is just starting
        waitOnFlip = True
        win.callOnFlip(instruction_response.clock.reset)  # t=0 on next screen flip
        win.callOnFlip(instruction_response.clearEvents, eventType='keyboard')  # clear events on next screen flip
    if instruction_response.status == STARTED and not waitOnFlip:
        theseKeys = instruction_response.getKeys(keyList=['space'], waitRelease=False)
        _instruction_response_allKeys.extend(theseKeys)
        if len(_instruction_response_allKeys):
            instruction_response.keys = _instruction_response_allKeys[-1].name  # just the last key pressed
            instruction_response.rt = _instruction_response_allKeys[-1].rt
            # a response ends the routine
            continueRoutine = False
    
    # check for quit (typically the Esc key)
    if endExpNow or defaultKeyboard.getKeys(keyList=["escape"]):
        core.quit()
        if eyetracker:
            eyetracker.setConnectionState(False)
    
    # check if all components have finished
    if not continueRoutine:  # a component has requested a forced-end of Routine
        routineForceEnded = True
        break
    continueRoutine = False  # will revert to True if at least one component still running
    for thisComponent in InstructionComponents:
        if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
            continueRoutine = True
            break  # at least one component has not yet finished
    
    # refresh the screen
    if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
        win.flip()

# --- Ending Routine "Instruction" ---
for thisComponent in InstructionComponents:
    if hasattr(thisComponent, "setAutoDraw"):
        thisComponent.setAutoDraw(False)
# check responses
if instruction_response.keys in ['', [], None]:  # No response was made
    instruction_response.keys = None
thisExp.addData('instruction_response.keys',instruction_response.keys)
if instruction_response.keys != None:  # we had a response
    thisExp.addData('instruction_response.rt', instruction_response.rt)
thisExp.nextEntry()
# the Routine "Instruction" was not non-slip safe, so reset the non-slip timer
routineTimer.reset()

# set up handler to look after randomisation of conditions etc
stroop_trials = data.TrialHandler(nReps=2.0, method='random', 
    extraInfo=expInfo, originPath=-1,
    trialList=data.importConditions('C:/Users/elnaz/Desktop/stroop/condition.xlsx'),
    seed=None, name='stroop_trials')
thisExp.addLoop(stroop_trials)  # add the loop to the experiment
thisStroop_trial = stroop_trials.trialList[0]  # so we can initialise stimuli with some values
# abbreviate parameter names if possible (e.g. rgb = thisStroop_trial.rgb)
if thisStroop_trial != None:
    for paramName in thisStroop_trial:
        exec('{} = thisStroop_trial[paramName]'.format(paramName))

for thisStroop_trial in stroop_trials:
    currentLoop = stroop_trials
    # abbreviate parameter names if possible (e.g. rgb = thisStroop_trial.rgb)
    if thisStroop_trial != None:
        for paramName in thisStroop_trial:
            exec('{} = thisStroop_trial[paramName]'.format(paramName))
    
    # --- Prepare to start Routine "Words" ---
    continueRoutine = True
    # update component parameters for each repeat
    word_text.setColor(color, colorSpace='rgb')
    word_text.setText(word)
    word_response.keys = []
    word_response.rt = []
    _word_response_allKeys = []
    # keep track of which components have finished
    WordsComponents = [word_text, word_response]
    for thisComponent in WordsComponents:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "Words" ---
    routineForceEnded = not continueRoutine
    while continueRoutine and routineTimer.getTime() < 5.0:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *word_text* updates
        
        # if word_text is starting this frame...
        if word_text.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            word_text.frameNStart = frameN  # exact frame index
            word_text.tStart = t  # local t and not account for scr refresh
            word_text.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(word_text, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'word_text.started')
            # update status
            word_text.status = STARTED
            word_text.setAutoDraw(True)
        
        # if word_text is active this frame...
        if word_text.status == STARTED:
            # update params
            pass
        
        # if word_text is stopping this frame...
        if word_text.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > word_text.tStartRefresh + 5.0-frameTolerance:
                # keep track of stop time/frame for later
                word_text.tStop = t  # not accounting for scr refresh
                word_text.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'word_text.stopped')
                # update status
                word_text.status = FINISHED
                word_text.setAutoDraw(False)
        
        # *word_response* updates
        waitOnFlip = False
        
        # if word_response is starting this frame...
        if word_response.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            word_response.frameNStart = frameN  # exact frame index
            word_response.tStart = t  # local t and not account for scr refresh
            word_response.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(word_response, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'word_response.started')
            # update status
            word_response.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(word_response.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(word_response.clearEvents, eventType='keyboard')  # clear events on next screen flip
        
        # if word_response is stopping this frame...
        if word_response.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > word_response.tStartRefresh + 5.0-frameTolerance:
                # keep track of stop time/frame for later
                word_response.tStop = t  # not accounting for scr refresh
                word_response.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'word_response.stopped')
                # update status
                word_response.status = FINISHED
                word_response.status = FINISHED
        if word_response.status == STARTED and not waitOnFlip:
            theseKeys = word_response.getKeys(keyList=['r','g','b'], waitRelease=False)
            _word_response_allKeys.extend(theseKeys)
            if len(_word_response_allKeys):
                word_response.keys = _word_response_allKeys[-1].name  # just the last key pressed
                word_response.rt = _word_response_allKeys[-1].rt
                # was this correct?
                if (word_response.keys == str(answer)) or (word_response.keys == answer):
                    word_response.corr = 1
                else:
                    word_response.corr = 0
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if endExpNow or defaultKeyboard.getKeys(keyList=["escape"]):
            core.quit()
            if eyetracker:
                eyetracker.setConnectionState(False)
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in WordsComponents:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "Words" ---
    for thisComponent in WordsComponents:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # check responses
    if word_response.keys in ['', [], None]:  # No response was made
        word_response.keys = None
        # was no response the correct answer?!
        if str(answer).lower() == 'none':
           word_response.corr = 1;  # correct non-response
        else:
           word_response.corr = 0;  # failed to respond (incorrectly)
    # store data for stroop_trials (TrialHandler)
    stroop_trials.addData('word_response.keys',word_response.keys)
    stroop_trials.addData('word_response.corr', word_response.corr)
    if word_response.keys != None:  # we had a response
        stroop_trials.addData('word_response.rt', word_response.rt)
    # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
    if routineForceEnded:
        routineTimer.reset()
    else:
        routineTimer.addTime(-5.000000)
    thisExp.nextEntry()
    
# completed 2.0 repeats of 'stroop_trials'


# --- Prepare to start Routine "Thanks" ---
continueRoutine = True
# update component parameters for each repeat
# keep track of which components have finished
ThanksComponents = [End]
for thisComponent in ThanksComponents:
    thisComponent.tStart = None
    thisComponent.tStop = None
    thisComponent.tStartRefresh = None
    thisComponent.tStopRefresh = None
    if hasattr(thisComponent, 'status'):
        thisComponent.status = NOT_STARTED
# reset timers
t = 0
_timeToFirstFrame = win.getFutureFlipTime(clock="now")
frameN = -1

# --- Run Routine "Thanks" ---
routineForceEnded = not continueRoutine
while continueRoutine and routineTimer.getTime() < 5.0:
    # get current time
    t = routineTimer.getTime()
    tThisFlip = win.getFutureFlipTime(clock=routineTimer)
    tThisFlipGlobal = win.getFutureFlipTime(clock=None)
    frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
    # update/draw components on each frame
    
    # *End* updates
    
    # if End is starting this frame...
    if End.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
        # keep track of start time/frame for later
        End.frameNStart = frameN  # exact frame index
        End.tStart = t  # local t and not account for scr refresh
        End.tStartRefresh = tThisFlipGlobal  # on global time
        win.timeOnFlip(End, 'tStartRefresh')  # time at next scr refresh
        # add timestamp to datafile
        thisExp.timestampOnFlip(win, 'End.started')
        # update status
        End.status = STARTED
        End.setAutoDraw(True)
    
    # if End is active this frame...
    if End.status == STARTED:
        # update params
        pass
    
    # if End is stopping this frame...
    if End.status == STARTED:
        # is it time to stop? (based on global clock, using actual start)
        if tThisFlipGlobal > End.tStartRefresh + 5.0-frameTolerance:
            # keep track of stop time/frame for later
            End.tStop = t  # not accounting for scr refresh
            End.frameNStop = frameN  # exact frame index
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'End.stopped')
            # update status
            End.status = FINISHED
            End.setAutoDraw(False)
    
    # check for quit (typically the Esc key)
    if endExpNow or defaultKeyboard.getKeys(keyList=["escape"]):
        core.quit()
        if eyetracker:
            eyetracker.setConnectionState(False)
    
    # check if all components have finished
    if not continueRoutine:  # a component has requested a forced-end of Routine
        routineForceEnded = True
        break
    continueRoutine = False  # will revert to True if at least one component still running
    for thisComponent in ThanksComponents:
        if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
            continueRoutine = True
            break  # at least one component has not yet finished
    
    # refresh the screen
    if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
        win.flip()

# --- Ending Routine "Thanks" ---
for thisComponent in ThanksComponents:
    if hasattr(thisComponent, "setAutoDraw"):
        thisComponent.setAutoDraw(False)
# using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
if routineForceEnded:
    routineTimer.reset()
else:
    routineTimer.addTime(-5.000000)

# --- End experiment ---
# Flip one final time so any remaining win.callOnFlip() 
# and win.timeOnFlip() tasks get executed before quitting
win.flip()

# these shouldn't be strictly necessary (should auto-save)
thisExp.saveAsWideText(filename+'.csv', delim='auto')
thisExp.saveAsPickle(filename)
logging.flush()
# make sure everything is closed down
if eyetracker:
    eyetracker.setConnectionState(False)
thisExp.abort()  # or data files will save again on exit
win.close()
core.quit()
