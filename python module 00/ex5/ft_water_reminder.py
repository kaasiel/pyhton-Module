#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_water_reminder.py                                 :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: belaindr <belaindr@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/13 11:06:59 by belaindr            #+#    #+#            #
#   Updated: 2026/04/13 13:49:42 by belaindr           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def ft_water_reminder():
    days = input("Days since last watering: ")
    if (int(days) > 2):
        print("Water the plants !")
    else:
        print("The plants are fine")
