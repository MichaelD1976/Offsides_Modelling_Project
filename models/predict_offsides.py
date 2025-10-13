import numpy as np

'''
Saved as single functions
'''

def predict_home_offsides(HG_Exp, ht_h_r_av_f, at_a_r_av_ag):
    h_pred_raw = np.exp(-0.2340
                + 0.0607*HG_Exp
                + 0.1257*ht_h_r_av_f
                + 0.2692*at_a_r_av_ag) 
    correction_adj = -0.0654 * h_pred_raw + 0.1216
    h_pred = h_pred_raw + correction_adj
    return h_pred, HG_Exp, ht_h_r_av_f, at_a_r_av_ag, correction_adj


def predict_away_offsides(AG_Exp, ht_h_r_av_ag, at_a_r_av_f):
    a_pred_raw = np.exp(-0.3112
                + 0.1024*AG_Exp
                + 0.2877*ht_h_r_av_ag
                + 0.1250*at_a_r_av_f) 
    correction_adj = -0.0500 * a_pred_raw + 0.0868
    a_pred = a_pred_raw + correction_adj   
    return a_pred, AG_Exp, ht_h_r_av_ag, at_a_r_av_f, correction_adj
