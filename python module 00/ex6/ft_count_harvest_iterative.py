#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_count_harvest_iterative.py                        :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: belaindr <belaindr@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/13 11:15:27 by belaindr            #+#    #+#            #
#   Updated: 2026/04/13 13:50:03 by belaindr           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def ft_count_harvest_iterative():
    days = input("Days until harvest: ")
    i = 0
    while i < int(days):
        print("Day ", i + 1)
        i += 1
    if i == int(days):
        print("Harvest time!")
