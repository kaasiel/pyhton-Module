#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#    ft_harvest_total.py                                 :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: belaindr <belaindr@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/13 10:30:30 by belaindr            #+#    #+#            #
#   Updated: 2026/04/13 13:49:36 by belaindr           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def ft_harvest_total():
    day_1 = input("Day 1 harvest: ")
    day_2 = input("Day 2 harvest: ")
    day_3 = input("Day 3 harvest: ")
    sum = int(day_1) + int(day_2) + int(day_3)
    print("Total harvest: ", sum)
