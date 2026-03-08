from lib.test.evaluation.environment import EnvSettings

def local_env_settings():
    settings = EnvSettings()

    # Set your local paths here.

    settings.davis_dir = ''
    settings.got10k_lmdb_path = '/home/quangnv/Quang/Git/object_detection/single_object_tracking/ROMTrack/data/got10k_lmdb'
    settings.got10k_path = '/home/quangnv/Quang/Git/object_detection/single_object_tracking/ROMTrack/data/got10k'
    settings.got_packed_results_path = ''
    settings.got_reports_path = ''
    settings.lasot_extension_subset_path = '/home/quangnv/Quang/Git/object_detection/single_object_tracking/ROMTrack/data/lasot_ext'
    settings.lasot_lmdb_path = '/home/quangnv/Quang/Git/object_detection/single_object_tracking/ROMTrack/data/lasot_lmdb'
    settings.lasot_path = '/home/quangnv/Quang/Git/object_detection/single_object_tracking/ROMTrack/data/lasot'
    settings.network_path = '/home/quangnv/Quang/Git/object_detection/single_object_tracking/ROMTrack/test/networks'    # Where tracking networks are stored.
    settings.nfs_path = '/home/quangnv/Quang/Git/object_detection/single_object_tracking/ROMTrack/data/nfs'
    settings.otb_path = '/home/quangnv/Quang/Git/object_detection/single_object_tracking/ROMTrack/data/OTB2015'
    settings.prj_dir = '/home/quangnv/Quang/Git/object_detection/single_object_tracking/ROMTrack'
    settings.result_plot_path = '/home/quangnv/Quang/Git/object_detection/single_object_tracking/ROMTrack/test/result_plots'
    settings.results_path = '/home/quangnv/Quang/Git/object_detection/single_object_tracking/ROMTrack/test/tracking_results'    # Where to store tracking results
    settings.save_dir = '/home/quangnv/Quang/Git/object_detection/single_object_tracking/ROMTrack'
    settings.segmentation_path = '/home/quangnv/Quang/Git/object_detection/single_object_tracking/ROMTrack/test/segmentation_results'
    settings.tc128_path = '/home/quangnv/Quang/Git/object_detection/single_object_tracking/ROMTrack/data/TC128'
    settings.tn_packed_results_path = ''
    settings.tnl2k_path = '/home/quangnv/Quang/Git/object_detection/single_object_tracking/ROMTrack/data/TNL2K_test'
    settings.tpl_path = ''
    settings.trackingnet_path = '/home/quangnv/Quang/Git/object_detection/single_object_tracking/ROMTrack/data/trackingnet'
    settings.uav_path = '/home/quangnv/Quang/Git/object_detection/single_object_tracking/ROMTrack/data/UAV123'
    settings.vot20_path = '/home/quangnv/Quang/Git/object_detection/single_object_tracking/ROMTrack/data/vot2020'
    settings.vot_path = '/home/quangnv/Quang/Git/object_detection/single_object_tracking/ROMTrack/data/VOT2019'
    settings.youtubevos_dir = ''

    return settings

