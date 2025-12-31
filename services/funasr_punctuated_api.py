"""
FunASR 标点增强版API服务器 - 使用官方推荐方法
通过在AutoModel初始化时指定punc_model来实现标点恢复
"""
import os
import tempfile
import time
from funasr import AutoModel
import torch
import logging
from flask import Flask, request, jsonify, send_file

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

class FunASRPunctuated:
    def __init__(self):
        self.model = None
        self.load_model()
    
    def load_model(self):
        """加载带标点符号的ASR模型 - 使用官方推荐方法"""
        logger.info("Loading FunASR paraformer-zh model with punctuation...")
        try:
            # 使用FunASR官方推荐的方法：在初始化时指定punc_model
            self.model = AutoModel(
                model="paraformer-zh",
                vad_model="fsmn-vad",      # 语音活动检测模型
                punc_model="ct-punc",      # 标点符号恢复模型
                disable_update=True
            )
            logger.info("FunASR model with punctuation loaded successfully!")
        except Exception as e:
            logger.error(f"Failed to load model with punctuation: {e}")
            # 如果失败，尝试仅加载ASR模型
            logger.info("Falling back to ASR-only model...")
            self.model = AutoModel(
                model="paraformer-zh",
                vad_model="fsmn-vad",
                disable_update=True
            )
            logger.info("ASR-only model loaded as fallback")
    
    def transcribe_audio(self, audio_path):
        """转录音频文件，自动添加标点符号"""
        try:
            start_time = time.time()
            logger.info(f"Processing audio file: {audio_path}")
            
            # 使用模型进行转录（自动包含标点符号）
            result = self.model.generate(input=audio_path)
            text_with_punctuation = result[0]["text"] if result and len(result) > 0 else ""
            
            processing_time = time.time() - start_time
            logger.info(f"Transcription completed in {processing_time:.2f}s")
            logger.info(f"Text with punctuation: {text_with_punctuation}")
            
            return {
                "text": text_with_punctuation,
                "processing_time": processing_time,
                "model": "funasr_paraformer_zh_with_punctuation"
            }
        except Exception as e:
            logger.error(f"Transcription failed: {e}")
            return {
                "error": str(e),
                "text": ""
            }

# Global ASR server instance
asr_server = None

@app.route('/health', methods=['GET'])
def health():
    """健康检查端点"""
    punctuation_enabled = hasattr(asr_server.model, 'punc_model') or 'ct-punc' in str(asr_server.model)
    return jsonify({
        "status": "healthy",
        "model_loaded": asr_server.model is not None,
        "punctuation_enabled": punctuation_enabled,
        "asr_system": "FunASR with Punctuation (Official Method)"
    })

@app.route('/v1/audio/transcriptions', methods=['POST'])
def openai_compatible_transcribe():
    """OpenAI兼容转录端点"""
    if 'file' not in request.files:
        return jsonify({"error": "No audio file provided"}), 400
    
    audio_file = request.files['file']
    
    if audio_file.filename == '':
        return jsonify({"error": "No audio file selected"}), 400
    
    # 创建临时文件保存上传的音频
    with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as temp_audio:
        audio_file.save(temp_audio.name)
        temp_path = temp_audio.name
    
    try:
        # 处理音频文件
        result = asr_server.transcribe_audio(temp_path)
        
        # 清理临时文件
        os.unlink(temp_path)
        
        # 格式化为OpenAI兼容的响应
        return jsonify({
            "text": result.get("text", ""),
            "processing_time": result.get("processing_time", 0),
            "model": result.get("model", "funasr")
        })
    except Exception as e:
        # 确保即使出现错误也清理临时文件
        if os.path.exists(temp_path):
            os.unlink(temp_path)
        return jsonify({"error": str(e)}), 500

@app.route('/v1/audio/translations', methods=['POST'])
def openai_compatible_translate():
    """OpenAI兼容翻译端点"""
    return openai_compatible_transcribe()

@app.route('/asr', methods=['POST'])
def asr():
    """主要ASR端点"""
    if 'audio' not in request.files:
        return jsonify({"error": "No audio file provided"}), 400
    
    audio_file = request.files['audio']
    
    if audio_file.filename == '':
        return jsonify({"error": "No audio file selected"}), 400
    
    # 创建临时文件
    with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as temp_audio:
        audio_file.save(temp_audio.name)
        temp_path = temp_audio.name
    
    try:
        # 处理音频文件
        result = asr_server.transcribe_audio(temp_path)
        
        # 清理临时文件
        os.unlink(temp_path)
        
        return jsonify(result)
    except Exception as e:
        # 确保即使出现错误也清理临时文件
        if os.path.exists(temp_path):
            os.unlink(temp_path)
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    try:
        # 初始化ASR服务器
        asr_server = FunASRPunctuated()
        
        # 运行Flask应用
        logger.info("Starting FunASR API server with official punctuation method on http://localhost:7863")
        app.run(host='0.0.0.0', port=7863, debug=False)
        
    except Exception as e:
        logger.error(f"Failed to start FunASR API server: {e}")