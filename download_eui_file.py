from sunpy.time import TimeRange
from sunpy.net import scraper
import parfive, pdb

##### Code to fetch EUI short exposure files
def get_eui_filelist(timerange):
    """
    Function to list all available EUI-HRI files from SIDC
    
    Parameters
    ----------
    timerange : `sunpy.time.TimeRange`
        timerange of interest
        
    Returns
    -------
    `list` of files
    """
    eui_pattern = ("https://www.sidc.be/EUI/data/{level}/%Y/%m/%d/"
                   "solo_{level}_eui-{descriptor}_%Y%m%dT%H%M%S.*\.fits")

    eui_scraper = scraper.Scraper(eui_pattern, level="L2", descriptor='fsi174-image') #### descripter = 'fsi174-image-short' for short exposure time files
    eui_file_urls = eui_scraper.filelist(timerange)
    #print(eui_file_urls)
    return eui_file_urls

def fetch_eui_files(timerange):
    """
    Download the EUI url files passed. Downloads them to a folder named based on timerange.
    
    Parameters
    ----------
    eui_file_urls: `list`
        list of EUI file urls
    timerange : `sunpy.time.TimeRange`
        timerange of files (for file naming) 

    Returns
    -------
    parfive results object with local file paths
    """
    eui_file_urls = get_eui_filelist(timerange)
    downloader = parfive.Downloader()
    
    for f in eui_file_urls:
	    	print(f)
	    	downloader.enqueue_file(f,path='./')
    
    files = downloader.download()  
    print(files)
    pdb.set_trace()
    return files
    
start_t = '2023-01-10T00:00:00'
end_t = '2023-01-10T02:00:00'

timerange = TimeRange(start_t, end_t)
fetch_eui_files(timerange)  
