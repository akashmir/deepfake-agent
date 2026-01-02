"""
Dataset Loader for Agentic Deepfake Detection
Supports FaceForensics++, Celeb-DF, DFDC, and custom video folders
"""
import os
import cv2
import json
import random
from pathlib import Path
from typing import List, Dict, Tuple, Optional, Generator
from dataclasses import dataclass
from enum import Enum


class DatasetType(Enum):
    FACEFORENSICS = "faceforensics"
    CELEB_DF = "celeb_df"
    DFDC = "dfdc"
    CUSTOM = "custom"


@dataclass
class VideoSample:
    """Represents a single video sample"""
    path: str
    label: str  # "REAL" or "FAKE"
    dataset: str
    method: Optional[str] = None  # e.g., "Deepfakes", "Face2Face"
    compression: Optional[str] = None  # e.g., "c23", "c40"


class DeepfakeDatasetLoader:
    """
    Universal dataset loader for deepfake detection datasets
    
    Supported datasets:
    - FaceForensics++ (FF++)
    - Celeb-DF v2
    - DFDC (Deepfake Detection Challenge)
    - Custom folder structure
    """
    
    def __init__(self, dataset_root: str, dataset_type: DatasetType = DatasetType.CUSTOM):
        """
        Initialize the dataset loader
        
        Args:
            dataset_root: Root directory of the dataset
            dataset_type: Type of dataset (for automatic structure detection)
        """
        self.dataset_root = Path(dataset_root)
        self.dataset_type = dataset_type
        self.samples: List[VideoSample] = []
        
        if not self.dataset_root.exists():
            print(f"⚠️  Warning: Dataset path does not exist: {dataset_root}")
            print("   Creating placeholder structure for demo...")
            self._create_placeholder_structure()
        else:
            self._load_dataset()
    
    def _create_placeholder_structure(self):
        """Create a placeholder dataset structure for testing"""
        self.dataset_root.mkdir(parents=True, exist_ok=True)
        
        # Create folder structure
        (self.dataset_root / "real").mkdir(exist_ok=True)
        (self.dataset_root / "fake").mkdir(exist_ok=True)
        
        readme_content = """# Dataset Placeholder

This is a placeholder dataset structure. To use real data:

## Option 1: FaceForensics++
1. Request access: https://github.com/ondyari/FaceForensics
2. Download and extract to this folder
3. Folder structure should be:
   ```
   dataset/
   ├── original_sequences/
   │   └── youtube/
   │       └── c23/
   │           └── videos/
   └── manipulated_sequences/
       └── Deepfakes/
           └── c23/
               └── videos/
   ```

## Option 2: Celeb-DF
1. Request access: https://github.com/yuezunli/celeb-deepfakeforensics
2. Structure:
   ```
   dataset/
   ├── Celeb-real/
   └── Celeb-synthesis/
   ```

## Option 3: Custom Videos
1. Place real videos in: dataset/real/
2. Place fake videos in: dataset/fake/

## Option 4: DFDC from Kaggle
1. Download from: https://www.kaggle.com/c/deepfake-detection-challenge
2. Extract and update dataset path
"""
        with open(self.dataset_root / "README.md", "w") as f:
            f.write(readme_content)
        
        print(f"📁 Created placeholder structure at: {self.dataset_root}")
        print("   Add videos to 'real/' and 'fake/' folders")
    
    def _load_dataset(self):
        """Load dataset based on type"""
        if self.dataset_type == DatasetType.FACEFORENSICS:
            self._load_faceforensics()
        elif self.dataset_type == DatasetType.CELEB_DF:
            self._load_celeb_df()
        elif self.dataset_type == DatasetType.DFDC:
            self._load_dfdc()
        else:
            self._load_custom()
        
        print(f"✅ Loaded {len(self.samples)} samples from {self.dataset_type.value}")
    
    def _load_faceforensics(self):
        """Load FaceForensics++ dataset structure"""
        # Real videos
        real_path = self.dataset_root / "original_sequences" / "youtube" / "c23" / "videos"
        if real_path.exists():
            for video in real_path.glob("*.mp4"):
                self.samples.append(VideoSample(
                    path=str(video),
                    label="REAL",
                    dataset="FaceForensics++",
                    method="original",
                    compression="c23"
                ))
        
        # Fake videos - multiple methods
        methods = ["Deepfakes", "Face2Face", "FaceSwap", "NeuralTextures"]
        for method in methods:
            fake_path = self.dataset_root / "manipulated_sequences" / method / "c23" / "videos"
            if fake_path.exists():
                for video in fake_path.glob("*.mp4"):
                    self.samples.append(VideoSample(
                        path=str(video),
                        label="FAKE",
                        dataset="FaceForensics++",
                        method=method,
                        compression="c23"
                    ))
    
    def _load_celeb_df(self):
        """Load Celeb-DF dataset structure"""
        # Real celebrities
        real_path = self.dataset_root / "Celeb-real"
        if real_path.exists():
            for video in real_path.glob("*.mp4"):
                self.samples.append(VideoSample(
                    path=str(video),
                    label="REAL",
                    dataset="Celeb-DF"
                ))
        
        # Synthesized deepfakes
        fake_path = self.dataset_root / "Celeb-synthesis"
        if fake_path.exists():
            for video in fake_path.glob("*.mp4"):
                self.samples.append(VideoSample(
                    path=str(video),
                    label="FAKE",
                    dataset="Celeb-DF"
                ))
    
    def _load_dfdc(self):
        """Load DFDC dataset structure"""
        # DFDC uses metadata.json for labels
        for part_dir in self.dataset_root.glob("dfdc_train_part_*"):
            metadata_file = part_dir / "metadata.json"
            if metadata_file.exists():
                with open(metadata_file) as f:
                    metadata = json.load(f)
                
                for video_name, info in metadata.items():
                    video_path = part_dir / video_name
                    if video_path.exists():
                        self.samples.append(VideoSample(
                            path=str(video_path),
                            label="FAKE" if info.get("label") == "FAKE" else "REAL",
                            dataset="DFDC"
                        ))
    
    def _load_custom(self):
        """Load custom folder structure (real/ and fake/ folders)"""
        video_extensions = [".mp4", ".avi", ".mov", ".mkv", ".webm"]
        
        # Look for real videos
        real_paths = [
            self.dataset_root / "real",
            self.dataset_root / "Real",
            self.dataset_root / "REAL",
            self.dataset_root / "original",
            self.dataset_root / "authentic"
        ]
        
        for real_path in real_paths:
            if real_path.exists():
                for ext in video_extensions:
                    for video in real_path.glob(f"*{ext}"):
                        self.samples.append(VideoSample(
                            path=str(video),
                            label="REAL",
                            dataset="Custom"
                        ))
        
        # Look for fake videos
        fake_paths = [
            self.dataset_root / "fake",
            self.dataset_root / "Fake",
            self.dataset_root / "FAKE",
            self.dataset_root / "manipulated",
            self.dataset_root / "synthetic"
        ]
        
        for fake_path in fake_paths:
            if fake_path.exists():
                for ext in video_extensions:
                    for video in fake_path.glob(f"*{ext}"):
                        self.samples.append(VideoSample(
                            path=str(video),
                            label="FAKE",
                            dataset="Custom"
                        ))
    
    def get_samples(self, 
                    label: Optional[str] = None, 
                    method: Optional[str] = None,
                    limit: Optional[int] = None,
                    shuffle: bool = False) -> List[VideoSample]:
        """
        Get filtered samples
        
        Args:
            label: Filter by "REAL" or "FAKE"
            method: Filter by manipulation method (FF++ only)
            limit: Maximum number of samples
            shuffle: Randomize order
            
        Returns:
            List of VideoSample objects
        """
        samples = self.samples.copy()
        
        if label:
            samples = [s for s in samples if s.label == label]
        
        if method:
            samples = [s for s in samples if s.method == method]
        
        if shuffle:
            random.shuffle(samples)
        
        if limit:
            samples = samples[:limit]
        
        return samples
    
    def get_balanced_samples(self, n_per_class: int = 50) -> List[VideoSample]:
        """Get balanced samples (equal real and fake)"""
        real_samples = self.get_samples(label="REAL", shuffle=True, limit=n_per_class)
        fake_samples = self.get_samples(label="FAKE", shuffle=True, limit=n_per_class)
        
        samples = real_samples + fake_samples
        random.shuffle(samples)
        return samples
    
    def frame_generator(self, 
                        video_path: str, 
                        max_frames: int = 100,
                        skip_frames: int = 5) -> Generator[Tuple[int, any], None, None]:
        """
        Generate frames from a video
        
        Args:
            video_path: Path to video file
            max_frames: Maximum frames to extract
            skip_frames: Skip every N frames (for speed)
            
        Yields:
            Tuple of (frame_number, frame_array)
        """
        cap = cv2.VideoCapture(video_path)
        
        if not cap.isOpened():
            print(f"❌ Could not open video: {video_path}")
            return
        
        frame_count = 0
        extracted = 0
        
        while cap.isOpened() and extracted < max_frames:
            ret, frame = cap.read()
            if not ret:
                break
            
            if frame_count % skip_frames == 0:
                yield (frame_count, frame)
                extracted += 1
            
            frame_count += 1
        
        cap.release()
    
    def get_statistics(self) -> Dict:
        """Get dataset statistics"""
        stats = {
            "total_samples": len(self.samples),
            "real_samples": len([s for s in self.samples if s.label == "REAL"]),
            "fake_samples": len([s for s in self.samples if s.label == "FAKE"]),
            "datasets": {},
            "methods": {}
        }
        
        for sample in self.samples:
            # Count by dataset
            if sample.dataset not in stats["datasets"]:
                stats["datasets"][sample.dataset] = {"REAL": 0, "FAKE": 0}
            stats["datasets"][sample.dataset][sample.label] += 1
            
            # Count by method (if available)
            if sample.method:
                if sample.method not in stats["methods"]:
                    stats["methods"][sample.method] = 0
                stats["methods"][sample.method] += 1
        
        return stats
    
    def print_statistics(self):
        """Print dataset statistics"""
        stats = self.get_statistics()
        
        print("\n" + "=" * 60)
        print("📊 DATASET STATISTICS")
        print("=" * 60)
        print(f"Total samples: {stats['total_samples']}")
        print(f"  Real: {stats['real_samples']}")
        print(f"  Fake: {stats['fake_samples']}")
        
        if stats['real_samples'] > 0:
            ratio = stats['fake_samples'] / stats['real_samples']
            print(f"  Ratio (Fake:Real): {ratio:.2f}:1")
        
        print("\nBy Dataset:")
        for dataset, counts in stats['datasets'].items():
            print(f"  {dataset}: {counts['REAL']} real, {counts['FAKE']} fake")
        
        if stats['methods']:
            print("\nBy Method:")
            for method, count in stats['methods'].items():
                print(f"  {method}: {count}")
        
        print("=" * 60 + "\n")


def download_sample_videos():
    """
    Instructions and helper for downloading sample videos
    """
    print("\n" + "=" * 70)
    print("📥 HOW TO GET DEEPFAKE DATASETS")
    print("=" * 70)
    
    print("""
1. FACEFORENSICS++ (Recommended for Research)
   ─────────────────────────────────────────────
   Link: https://github.com/ondyari/FaceForensics
   Form: https://docs.google.com/forms/d/e/1FAIpQLSdRRR3L5zAv6tQ_CKxmK4W96tAab_pfBu2EKAgQbeDVhmXagg/viewform
   
   After approval, run:
   $ python download-FaceForensics.py ./dataset -d DeepFakeDetection -c c23 -t videos

2. CELEB-DF V2 (High Quality Deepfakes)
   ─────────────────────────────────────────────
   Link: https://github.com/yuezunli/celeb-deepfakeforensics
   Request academic access via their form.

3. DFDC from Kaggle (Largest Dataset - Quick Start)
   ─────────────────────────────────────────────
   Link: https://www.kaggle.com/c/deepfake-detection-challenge
   
   $ pip install kaggle
   $ kaggle competitions download -c deepfake-detection-challenge

4. SAMPLE VIDEOS (For Quick Testing)
   ─────────────────────────────────────────────
   YouTube search: "deepfake examples" or "face swap AI"
   Download with: yt-dlp <url>
   
   Place in:
   - dataset/real/  (original videos)
   - dataset/fake/  (deepfake videos)

5. CREATE YOUR OWN (Using Your Webcam)
   ─────────────────────────────────────────────
   Real: Record yourself normally
   Fake: Use apps like Reface, DeepFaceLab to create samples
""")
    print("=" * 70 + "\n")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Deepfake Dataset Loader")
    parser.add_argument("--path", type=str, default="./dataset",
                       help="Path to dataset folder")
    parser.add_argument("--type", type=str, default="custom",
                       choices=["faceforensics", "celeb_df", "dfdc", "custom"],
                       help="Dataset type")
    parser.add_argument("--info", action="store_true",
                       help="Show download instructions")
    
    args = parser.parse_args()
    
    if args.info:
        download_sample_videos()
    else:
        dataset_type = DatasetType(args.type)
        loader = DeepfakeDatasetLoader(args.path, dataset_type)
        loader.print_statistics()
